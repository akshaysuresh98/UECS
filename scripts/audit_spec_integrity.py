#!/usr/bin/env python3
"""Look for missing parts and contradictions in Markdown specifications (ARCH-03, GOV-04).

Usage: python3 scripts/audit_spec_integrity.py [folder] [--final] [--json FILE]
Exit code: 0 no certain fault, 1 certain fault, 2 could not check.

--final treats TBD, TODO, and similar as faults, for a document that should be finished.
It cannot tell whether a cited law, standard, or report says what the document claims.
"""
import re
import sys
from collections import defaultdict
from urllib.parse import unquote

sys.dont_write_bytecode = True
import audit_common as common  # noqa: E402

LINK = re.compile(r"(?<!!)\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+[\"'][^)]*)?\)")
CODE_SPAN = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)")
SECTION = re.compile(r"(\S+\s+)?(?:\b[Ss]ections?\s+|§\s?)(\d{1,2}(?:\.\d+)*)\b(?!\s*(?:%|\)))(\s+of\s+(?!(?:this|the) (?:document|plan|spec|page)))?")
NOT_A_SOURCE = {"see", "in", "and", "or", "the", "per", "to", "from", "under", "with", "by", "as", "of", "at", "than",
                "is", "are", "also", "both", "new", "follow", "follows", "read", "meet", "meets", "this", "our"}
HEADING_NUMBER = re.compile(r"^(?:[Ss]ection\s+|§\s?)?(\d+(?:\.\d+)*)[.):]?\s")
PLACEHOLDER = re.compile(r"\b(TBD|TBC|TODO|FIXME|XXX)\b|\b(lorem ipsum)\b|\[(?:insert|placeholder)[^\]]*\]", re.I)
UNITS = {"kb": 1, "kib": 1, "mb": 1000, "mib": 1000, "gb": 1e6, "gib": 1e6,
         "ms": .001, "millisecond": .001, "s": 1, "sec": 1, "second": 1, "min": 60, "minute": 60, "h": 3600, "hour": 3600}
SIZE = r"(\d+(?:\.\d+)?)\s?(KiB|MiB|GiB|KB|MB|GB)\b"
TIME = r"(\d+(?:\.\d+)?)\s?-?(ms|milliseconds?|seconds?|sec|s|minutes?|min|hours?|h)\b"
EXACT = r"(?!\s*(?:\+|or (?:newer|later|above|higher)))"  # "3.11 or newer" is a lower limit, not the version in use
# (what, words that must stand in the same sentence, number and unit)
TOPICS = [
    ("request size limit", r"(?=.*\b(body|payload|request|upload)\b)(?=.*\b(limit|max|maximum|cap|up to|at most)\b)", SIZE),
    ("request timeout", r"(?=.*\b(request|upstream|http|client|server)\b)(?=.*\b(time-?out|deadline)\b)", TIME),
    ("requests per minute", r"", r"(\d[\d,]*)\s?(rpm|requests? (?:per|a|each) minute|requests?/min(?:ute)?)\b"),
    ("default budget", r"(?=.*\bdefault\b)(?=.*\b(budget|spend(?:ing)? (?:cap|limit))\b)", r"(\$)\s?(\d[\d,]*(?:\.\d+)?)"),
    ("Python version", r"", r"\b(Python)\s?(3\.\d+)\b" + EXACT),
    ("Node version", r"", r"\b(Node(?:\.js)?)\s?v?(\d{2})\b" + EXACT),
]


def slug(heading, seen):
    plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).replace("`", "").lower()
    base = re.sub(r"[^\w\- ]", "", plain).strip().replace(" ", "-")
    seen[base] += 1
    return base if seen[base] == 1 else f"{base}-{seen[base] - 1}"


class Document:
    def __init__(self, rel, text):
        self.rel, self.open_fence = rel, 0
        self.headings, self.anchors, self.prose = [], set(), []
        seen, fence, comment = defaultdict(int), "", False
        self.raw = text.split("\n")
        for number, line in enumerate(self.raw, 1):
            mark = re.match(r"\s{0,3}(?:[-*>]\s+|\d+\.\s+)*\s*(`{3,}|~{3,})(.*)$", line)
            if fence:
                if mark and mark.group(1)[0] == fence[0] and len(mark.group(1)) >= len(fence) and not mark.group(2).strip():
                    fence, self.open_fence = "", 0
                self.prose.append("")
                continue
            if mark and "`" not in mark.group(2):
                fence, self.open_fence = mark.group(1), number
                self.prose.append("")
                continue
            comment = comment or "<!--" in line
            if comment:
                comment = "-->" not in line
                line = re.sub(r"<!--.*?(-->|$)|^.*?-->", "", line)
            heading = re.match(r"\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$", line)
            if heading:
                self.headings.append((number, heading.group(2)))
                self.anchors.add(slug(heading.group(2), seen))
            self.anchors.update(re.findall(r"<a\s+(?:id|name)=[\"']([^\"']+)", line))
            self.prose.append(CODE_SPAN.sub(lambda m: "\u00a0" * len(m.group(0)), line))


def cells(line):
    return len(re.findall(r"(?<!\\)\|", line.strip().strip("|"))) + 1 if line.strip().strip("|") else 0


def check_links(doc, documents, root, report):
    for number, line in enumerate(doc.prose, 1):
        for target in LINK.findall(line):
            if re.match(r"[a-z][a-z0-9+.-]*:|//|/", target, re.I):
                continue
            path, _, anchor = unquote(target).partition("#")
            dest = (root / doc.rel).parent / path if path else root / doc.rel
            if not dest.exists():
                report.add("broken-link", "fail", "ARCH-03", f"Points at a file that is not there: {target}", doc.rel, number)
            elif anchor and dest.suffix.lower() == ".md":
                other = documents.get(dest.resolve())
                if other and anchor.lower() not in other.anchors:
                    report.add("broken-link", "fail", "ARCH-03", f"Points at a heading that is not there: {target}", doc.rel, number)


def check_sections(doc, report):
    known = {m.group(1) for _, h in doc.headings if (m := HEADING_NUMBER.match(h + " "))}
    if len(known) < 2:
        return  # headings carry no numbers, so a number here must mean another document
    for number, line in enumerate(doc.prose, 1):
        for match in SECTION.finditer(line):
            before, wanted, elsewhere = (match.group(1) or "").strip(" (,;:`\"'"), match.group(2), match.group(3)
            named = before and before.lower() not in NOT_A_SOURCE and (before[0].isupper() or re.search(r"\d|\.\w{2,4}\b", before))  # GDPR, v2.2, old.md
            if elsewhere or named or wanted in known or "\u00a0" in (match.group(1) or ""):  # that is a code span, such as a file name
                continue
            report.add("missing-section", "fail", "ARCH-03", f"Refers to section {wanted}, which this document does not have", doc.rel, number)


def check_decisions(documents, report):
    written = set()
    for doc in documents:
        for text in [doc.rel, *(h for _, h in doc.headings), *(line for line in doc.prose if re.match(r"\s*(\|\s*|[-*]\s+)?\**ADR-?\s?\d", line))]:
            written.update(int(n) for n in re.findall(r"ADR[-_ ]?0*(\d+)", text, re.I))
        if re.search(r"(^|/)(adrs?|decisions)/0*(\d+)", doc.rel, re.I):
            written.add(int(re.search(r"/0*(\d+)[^/]*$", doc.rel).group(1)))
    for doc in documents:
        for number, line in enumerate(doc.prose, 1):
            for name, digits in re.findall(r"\b(ADR[- ]?0*(\d+))\b", line):
                if int(digits) not in written:
                    report.add("missing-decision", "fail", "ARCH-03", f"Refers to {name}, and no document here records it", doc.rel, number)


def check_tables(doc, report):
    last = max((i for i, line in enumerate(doc.raw) if line.strip()), default=-1)
    i = 0
    while i < len(doc.prose):
        if not doc.prose[i].lstrip().startswith("|"):
            i += 1
            continue
        start = i
        while i < len(doc.prose) and doc.prose[i].strip() and "|" in doc.prose[i]:
            i += 1
        rows = doc.prose[start:i]
        ruled = len(rows) > 1 and re.fullmatch(r"\s*\|?[\s:|-]*-[\s:|-]*\|?\s*", rows[1])
        ends_document = i - 1 == last
        if not ruled:
            level = "fail" if ends_document else "check"
            report.add("cut-off-table" if ends_document else "uneven-table", level, "ARCH-03",
                       "Table has a heading row and no rows below it" if len(rows) == 1 else "Table has no line of dashes under its heading",
                       doc.rel, start + 1)
            continue
        width = cells(rows[0])
        for offset, row in enumerate(rows):
            odd = cells(row) != width
            closed = row.rstrip().endswith("|") or not rows[0].rstrip().endswith("|")
            if start + offset == last and offset > 1 and (odd or not closed):
                report.add("cut-off-table", "fail", "ARCH-03", "The document ends in the middle of a table row", doc.rel, start + offset + 1)
            elif odd:
                report.add("uneven-table", "check", "ARCH-03", f"Row has {cells(row)} cells and the heading has {width}", doc.rel, start + offset + 1)


def check_placeholders(doc, final, report):
    for number, line in enumerate(doc.prose, 1):
        match = PLACEHOLDER.search(line)
        if match:
            report.add("placeholder", "fail" if final else "check", "ARCH-03", f"Not filled in: {match.group(0)}", doc.rel, number)


def check_numbers(documents, report):
    for topic, words, value in TOPICS:
        places = defaultdict(dict)
        for doc in documents:
            for number, line in enumerate(doc.prose, 1):
                for sentence in re.split(r"(?<=[.;!?])\s+", line):
                    if words and not re.match(words, sentence, re.I):
                        continue
                    for a, b in re.findall(value, sentence, re.I):
                        unit = UNITS.get(b.lower().rstrip("s") or "s", UNITS.get(b.lower()))
                        if a[0].isdigit():
                            amount = float(a.replace(",", "")) * (unit or 1)
                        else:
                            amount = b
                        places[doc.rel].setdefault(amount, (number, sentence.strip()[:90]))
        names = sorted(places)
        for i, one in enumerate(names):
            for other in names[i + 1:]:
                if not set(places[one]) & set(places[other]):
                    (n, first), (m, second) = next(iter(places[one].values())), next(iter(places[other].values()))
                    report.add("numbers-disagree", "check", "GOV-04",
                               f"{topic}: {one}:{n} says \"{first}\"; {other}:{m} says \"{second}\"", one, n)


def audit(root, args, report):
    documents = {}
    for path, rel in common.walk(root, {".md", ".markdown"}):
        if common.is_fixture_path(rel):
            continue
        text = common.read_text(path, report, rel)
        if text is not None:
            documents[path.resolve()] = Document(rel, text)
    if not documents:
        raise common.AuditError("no Markdown document found")
    report.count(len(documents), "Markdown document(s)")
    for doc in documents.values():
        check_links(doc, documents, root, report)
        check_sections(doc, report)
        if doc.open_fence:
            report.add("open-code-block", "fail", "ARCH-03", "This code block is never closed, so the rest is hidden in it", doc.rel, doc.open_fence)
        else:
            check_tables(doc, report)
        check_placeholders(doc, args.final, report)
    check_decisions(list(documents.values()), report)
    check_numbers(list(documents.values()), report)
    report.skip("Whether cited laws, standards, and reports exist and say what the documents claim")
    report.skip("Web links, and documents that are not Markdown")


if __name__ == "__main__":
    sys.exit(common.main("audit_spec_integrity.py", __doc__.splitlines()[0], audit,
                         [(["--final"], {"action": "store_true", "help": "treat TBD and TODO as faults"})]))
