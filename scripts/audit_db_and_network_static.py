#!/usr/bin/env python3
"""Look for risky database, connection, and output code (DATA-17, DATA-18, SEC-15, SEC-43).

Usage: python3 scripts/audit_db_and_network_static.py [folder] [--include-tests] [--json FILE]
Exit code: 0 no certain fault, 1 certain fault, 2 could not check.

Python is parsed; JavaScript, TypeScript, and settings files are matched line by line.
To accept a line, end it with a comment that gives the reason:  uecs-ok: built by us in this step
"""
import ast
import re
import sys

sys.dont_write_bytecode = True
import audit_common as common  # noqa: E402

SCRIPT_FILES = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte", ".html"}
SETTINGS = {".env", ".toml", ".yaml", ".yml", ".ini", ".cfg", ".json", ".sh", ".conf"}
SOURCE = {".py", *SCRIPT_FILES}

# Capitals mark SQL, so there any name counts. In small letters only the usual names do, because labels say "Set role" too.
STAYS = re.compile(r"(?:^|;)\s*(?:SET\s+(?:SESSION\s+)?(?:ROLE\b|(?:[A-Za-z_]+\.[A-Za-z_]\w*)\s*(?:=|(?i:to)\b))"
                   r"|(?i:set\s+(?:session\s+)?(?:search_path|(?:app|request|jwt|tenant|rls|auth|session)\.[a-z_]\w*)\s*(?:=|to\b)))")
STAYS_CALL = re.compile(r"set_config\s*\(.*,\s*false\s*\)", re.I | re.S)
SHARED = re.compile(r"pgbouncer|pgpool|-pooler\.|ConnectionPool|create_(?:async_)?(?:pool|engine)\b|CONN_MAX_AGE|\bnew Pool\(|\bknex\(|PrismaClient"
                    r"|new Sequelize|new DataSource\(|from [\"']postgres[\"']")  # ways to hand one connection to many requests
SKIPS_RULES = re.compile(r"service_role|SUPABASE_SECRET|sb_secret_|\bBYPASSRLS\b", re.I)
IN_BROWSER = re.compile(r"\b(?:NEXT_PUBLIC|VITE|REACT_APP|EXPO_PUBLIC|PUBLIC|NUXT_PUBLIC)_\w*(?:SERVICE_ROLE|SECRET)\w*", re.I)
SSLMODE = re.compile(r"sslmode[\"']?\s*[=:]\s*[\"']?(disable|allow|prefer|require)\b", re.I)
LOCAL = re.compile(r"localhost|127\.0\.0\.1|\[?::1\]?|@(?:db|postgres)[:/]", re.I)
UNVERIFIED_JS = re.compile(r"rejectUnauthorized[\"']?\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED[\"']?\]?\s*[=:]\s*[\"']?0")
BIND = re.compile(r"(?<![\d.])0\.0\.0\.0(?![\d.]|/)")
DRAWS = re.compile(r"\.(innerHTML|outerHTML)\s*\+?=(?!=)(?!\s*[\"'`][^\"'`$]*[\"'`]\s*;?\s*$)|(dangerouslySetInnerHTML|v-html)\s*="
                   r"|\b(document\.write)\s*\(")
RUNS = re.compile(r"(?<![\w.$])(eval)\s*\((?!\s*[\"'][^\"']*[\"']\s*\))|\bnew\s+(Function)\s*\(")
FETCH_JS = re.compile(r"(?<![\w.$])(?:fetch|axios(?:\.\w+)?|got|request)\s*\(\s*(?![\"'/])(`(?!https?://[\w.-]+[/`:]|/)|[A-Za-z_$])")
ADDRESS_CHECK = re.compile(r"is_global|is_private|ip_address\(|ssrf|isPrivateIp|ipaddr|private[-_ ]?ip|request-filtering-agent|advocate", re.I)
WEB_CALLS = {"get", "post", "put", "patch", "delete", "head", "options", "request", "stream", "urlopen", "Request"}
WEB_MODULES = {"requests", "httpx", "urllib.request", "urllib3", "aiohttp"}


def dotted(node):
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    return ".".join(reversed([*parts, node.id])) if isinstance(node, ast.Name) else ""


def is_text(node):
    return isinstance(node, ast.Constant) and isinstance(node.value, str)


def fixed_host(node):
    """Whether an address argument names its host in the code."""
    if isinstance(node, ast.JoinedStr) and node.values:
        node = node.values[0]
    elif isinstance(node, ast.BinOp):
        return fixed_host(node.left)
    return is_text(node) and bool(re.match(r"https?://[\w.-]+(:\d+)?(/|$)", node.value))


class Scan:
    def __init__(self, rel, text, report):
        self.rel, self.report, self.lines = rel, report, text.split("\n")
        self.migration = bool(re.search(r"(^|/)(migrations?|alembic|supabase/seed)(/|$)", rel.lower()))
        self.seen, self.checks_addresses = set(), bool(ADDRESS_CHECK.search(text))

    def add(self, rule, level, test, message, line):
        if (rule, line, message) in self.seen:
            return
        self.seen.add((rule, line, message))
        if common.ACCEPTED.search(self.lines[line - 1] if 0 < line <= len(self.lines) else ""):
            self.report.accepted += 1
            return
        self.report.add(rule, level, test, message, self.rel, line)

    def query(self, text, line):
        if not self.migration and (STAYS.search(text) or STAYS_CALL.search(text)):
            self.add("session-setting", "fail", "DATA-18",
                     "This setting stays on the connection for the next request. Use SET LOCAL or set_config(..., true)", line)

    def connection(self, text, line):
        mode = SSLMODE.search(text)
        if mode and not LOCAL.search(text):
            weak = mode.group(1).lower() != "require"
            self.add("unverified-connection", "fail" if weak else "check", "DATA-17",
                     f"sslmode={mode.group(1)} " + ("may send data unencrypted" if weak else "encrypts but does not check who the server is")
                     + ". Use verify-full", line)

    def keys(self, text, line):
        if IN_BROWSER.search(text):
            self.add("rule-skipping-key", "fail", "SEC-08", "A secret key has a name that gets bundled into the browser", line)
        elif SKIPS_RULES.search(text) and not self.migration:
            self.add("rule-skipping-key", "check", "DATA-18",
                     "This key skips the database's row rules. Confirm that each query checks the customer itself", line)

    def bind(self, text, line):
        if BIND.search(text):
            self.add("open-bind", "check", "OPS-03", "Listens on every network address. Confirm that only the intended network can reach it", line)

    def fetch(self, line):
        if not self.checks_addresses:
            self.add("steerable-fetch", "check", "SEC-43",
                     "Fetches an address from a variable, and nothing in this file checks where it leads", line)


def sslmodes(node):
    """Values that Python code gives to sslmode: in a call, a dict, a default, or after "or"."""
    def named(key):
        return is_text(key) and key.value.lower() in {"sslmode", "pgsslmode"}

    if isinstance(node, ast.Dict):
        yield from (value for key, value in zip(node.keys, node.values) if named(key))
    elif isinstance(node, ast.Call):
        yield from (k.value for k in node.keywords if k.arg == "sslmode")
        if len(node.args) == 2 and named(node.args[0]):
            yield node.args[1]
    elif isinstance(node, ast.arguments):
        plain = [*node.posonlyargs, *node.args]
        yield from (value for arg, value in [*zip(plain[len(plain) - len(node.defaults):], node.defaults), *zip(node.kwonlyargs, node.kw_defaults)]
                    if arg.arg == "sslmode")
    elif isinstance(node, ast.BoolOp) and any(named(n) for value in node.values[:-1] for n in ast.walk(value)):
        yield node.values[-1]


def scan_python(scan, tree):
    comments = {id(n.value) for n in ast.walk(tree) if isinstance(n, ast.Expr) and is_text(n.value)}
    inside = {id(v) for n in ast.walk(tree) if isinstance(n, ast.JoinedStr) for v in ast.walk(n) if v is not n}
    web, prepared = set(), set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call) and dotted(node.value.func).split(".")[-1] == "Request":
            prepared.update(t.id for t in node.targets if isinstance(t, ast.Name))  # judged where it is built
        elif isinstance(node, ast.Import):
            web.update(a.asname or a.name for a in node.names if a.name in WEB_MODULES)
        elif isinstance(node, ast.ImportFrom) and node.module in WEB_MODULES:
            web.update(a.asname or a.name for a in node.names if a.name in WEB_CALLS)
    for node in ast.walk(tree):
        line = getattr(node, "lineno", 0)
        text = None
        if is_text(node) and id(node) not in comments and id(node) not in inside:
            text = node.value
        elif isinstance(node, ast.JoinedStr):
            text = "".join(v.value if is_text(v) else "x" for v in node.values)
        if text is not None:
            scan.query(text, line)
            scan.connection(text, line)
            scan.keys(text, line)
            scan.bind(text, line)
        elif isinstance(node, (ast.Name, ast.Attribute)):
            scan.keys(node.id if isinstance(node, ast.Name) else node.attr, line)
        for value in sslmodes(node):
            if is_text(value):
                near = [n.value for n in ast.walk(node) if is_text(n)] if isinstance(node, (ast.Call, ast.Dict)) else []
                scan.connection(f"sslmode={value.value} {' '.join(near)}", value.lineno)
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Attribute) and target.attr == "check_hostname" and getattr(node.value, "value", None) is False:
                    scan.add("unverified-connection", "fail", "DATA-17", "The server's name is not checked", line)
        if isinstance(node, (ast.Name, ast.Attribute)) and dotted(node).split(".")[-1] == "CERT_NONE":
            scan.add("unverified-connection", "fail", "DATA-17", "The server's certificate is not checked", line)
        if isinstance(node, ast.Call):
            python_call(scan, node, dotted(node.func), web, prepared, line)


def python_call(scan, node, name, web, prepared, line):
    keywords = {k.arg: k.value for k in node.keywords}
    if name.endswith("_create_unverified_context") or getattr(keywords.get("verify"), "value", None) is False:
        scan.add("unverified-connection", "fail", "DATA-17", "The server's certificate is not checked", line)
    if name == "pg8000.connect" or name.startswith("pg8000."):
        if getattr(keywords.get("ssl_context"), "value", None) is True:
            scan.add("unverified-connection", "check", "DATA-17", "ssl_context=True makes the fewest checks. Pass an SSLContext that verifies", line)
    if name in {"yaml.load", "yaml.load_all"}:
        loader = keywords.get("Loader") or (node.args[1] if len(node.args) > 1 else None)
        if loader is None or "Safe" not in dotted(loader):
            scan.add("unsafe-call", "fail", "SEC-15", f"{name} without a safe loader can run code from the file. Use yaml.safe_load", line)
    elif name in {"yaml.unsafe_load", "yaml.full_load"}:
        scan.add("unsafe-call", "fail" if "unsafe" in name else "check", "SEC-15", f"{name} accepts more than plain data", line)
    elif name in {"pickle.load", "pickle.loads", "cPickle.loads", "dill.loads", "marshal.loads"}:
        scan.add("unsafe-call", "check", "SEC-15", f"{name} runs code from the data. Confirm that outsiders cannot supply it", line)
    elif name in {"eval", "exec"} and node.args and not isinstance(node.args[0], ast.Constant):
        scan.add("unsafe-call", "check", "SEC-15", f"{name} runs text as code. Confirm where the text comes from", line)
    base, _, last = name.rpartition(".")
    called = (last in WEB_CALLS and (base in WEB_MODULES or base in web)) or (not base and last in web)
    if called:
        position = 1 if last in {"request", "stream"} and len(node.args) > 1 else 0
        address = keywords.get("url") or (node.args[position] if len(node.args) > position else None)
        if address is not None and not is_text(address) and not fixed_host(address) and dotted(address) not in prepared:
            scan.fetch(line)


def scan_script(scan):
    comment = False
    for line, text in enumerate(scan.lines, 1):
        stripped = text.strip()
        if comment or stripped.startswith(("//", "/*", "*", "<!--")):
            comment = (comment or stripped.startswith("/*")) and "*/" not in stripped
            continue
        for quoted in re.findall(r"`([^`]*)`?|\"([^\"]*)\"|'([^']*)'", text):
            scan.query(next(filter(None, quoted), ""), line)
        scan.connection(text, line)
        scan.keys(text, line)
        scan.bind(text, line)
        if UNVERIFIED_JS.search(text):
            scan.add("unverified-connection", "fail", "DATA-17", "The server's certificate is not checked", line)
        for pattern, message in ((DRAWS, "puts text on the page as HTML. Confirm that it cannot hold a script"),
                                 (RUNS, "runs text as code. Confirm where the text comes from")):
            for match in pattern.finditer(text):
                name = next(filter(None, match.groups()))
                scan.add("unsafe-call", "check", "SEC-24" if pattern is DRAWS else "SEC-15",
                         f"{'new Function' if name == 'Function' else name} {message}", line)
        if FETCH_JS.search(text) and not scan.rel.endswith(".html"):  # a page fetches from the visitor's own network
            scan.fetch(line)


def audit(root, args, report):
    checked, left_out, shared = 0, 0, False
    for path, rel in common.walk(root, SOURCE | SETTINGS, (".env",)):
        code = path.suffix.lower() in SOURCE
        if common.is_test_path(rel) and not args.include_tests:
            left_out += code
            continue
        text = common.read_text(path, report, rel)
        if text is None:
            continue
        shared = shared or bool(SHARED.search(text))
        scan = Scan(rel, text, report)
        if path.suffix.lower() == ".py":
            try:
                tree = ast.parse(text)
            except (SyntaxError, ValueError, RecursionError) as exc:
                report.skip(f"{rel}: not readable as Python {sys.version_info.major}.{sys.version_info.minor} ({type(exc).__name__})")
                continue
            scan_python(scan, tree)
        elif code:
            scan_script(scan)
        else:
            for line, content in enumerate(scan.lines, 1):
                if not content.lstrip().startswith(("#", ";", "//")):
                    scan.connection(content, line)
                    if IN_BROWSER.search(content):
                        scan.keys(content, line)
        checked += code
    for finding in report.findings:
        if finding["rule"] == "session-setting" and not shared:
            finding.update(level="check", message="This setting stays on the connection. Confirm that no pool or pooler lets two requests share it, "
                                                  "or use SET LOCAL or set_config(..., true)")
    if not checked and not left_out:
        raise common.AuditError("no Python, JavaScript, or TypeScript source found")
    report.count(checked, "source file(s)")
    if left_out:
        report.skip(f"{left_out} test file(s). Add --include-tests to read them")
    report.skip("Other languages, SQL files, and whether a lead can be reached. Trace each one before you report it (SEC-42)")


if __name__ == "__main__":
    sys.exit(common.main("audit_db_and_network_static.py", __doc__.splitlines()[0], audit,
                         [(["--include-tests"], {"action": "store_true", "help": "read test files too"})]))
