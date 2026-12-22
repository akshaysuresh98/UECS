#!/usr/bin/env python3
"""Check that the source register is current: audited recently, and every link still opens.

Usage: python3 scripts/check_sources.py [--max-age-days 90]

A link that opens does not prove the version written next to it is still right.
Read the page again when you re-audit, then update the audit date.
"""
import argparse
import http.client
import re
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

REGISTER = Path(__file__).resolve().parents[1] / "references" / "source-register.md"
REFUSES_SCRIPTS = {401, 403, 405, 406, 429}


def look_up(url):
    """Return "ok", "blocked", or what went wrong. Server errors and timeouts get a second try."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (uecs-source-check)"})
    problem = ""
    for _ in range(2):
        try:
            with urllib.request.urlopen(request, timeout=20):
                return "ok"
        except urllib.error.HTTPError as exc:
            if exc.code in REFUSES_SCRIPTS:
                return "blocked"
            problem = f"HTTP {exc.code}"
            if exc.code < 500:
                break
        except (OSError, http.client.HTTPException) as exc:
            problem = str(exc) or type(exc).__name__
    return problem


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--max-age-days", type=int, default=90)
    args = parser.parse_args()
    body = REGISTER.read_text(encoding="utf-8")

    audited = re.search(r"Audit date: (\d{4}-\d\d-\d\d)", body)
    age = (date.today() - date.fromisoformat(audited.group(1))).days if audited else None
    stale = age is None or age > args.max_age_days
    print(f"Last audit: {audited.group(1)}, {age} days ago" if audited else "No audit date found")
    if stale:
        print(f"FAIL: re-audit the register at least every {args.max_age_days} days")

    urls = sorted(set(re.findall(r"\]\((https?://[^)\s]+)\)", body)))
    with ThreadPoolExecutor(12) as pool:
        results = dict(zip(urls, pool.map(look_up, urls)))
    blocked = [u for u, r in results.items() if r == "blocked"]
    dead = {u: r for u, r in results.items() if r not in ("ok", "blocked")}
    print(f"Links: {len(urls)} checked, {len(dead)} dead, {len(blocked)} refuse scripts")
    for url in blocked:
        print(f"  open by hand: {url}")
    for url, reason in dead.items():
        print(f"  FAIL: {url} ({reason})")
    return 1 if stale or dead else 0


if __name__ == "__main__":
    raise SystemExit(main())
