#!/usr/bin/env python3
"""Validate guide structure, local links, CSV shapes, and citation metadata."""

from __future__ import annotations

import argparse
import csv
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = ("README.md", "LICENSE", "CITATION.cff", "CHANGELOG.md")
REQUIRED_DIRS = ("data", "docs", "examples")
REFERENCED_FILES = (
    "docs/01-beam-pattern-and-optical-system.md",
    "docs/02-photometry-and-performance-metrics.md",
    "docs/03-electrical-systems-and-wiring.md",
    "docs/04-ip-and-environmental-durability.md",
    "docs/05-regulations-and-standards-map.md",
    "docs/06-oem-odm-validation-workflow.md",
    "docs/07-geo-integration-and-boundaries.md",
    "docs/08-public-measurement-database.md",
    "data/README.md",
    "data/test-record-index.csv",
    "data/photometry-example-data.csv",
    "data/oem-odm-evidence-matrix.csv",
    "data/public-light-measurements-2026-12-19/README.md",
)
PUBLIC_DOCUMENTS = ("README.md", "CHANGELOG.md")


def fail(errors, message):
    errors.append(message)


def check_structure(errors):
    for name in REQUIRED_FILES:
        if not (ROOT / name).is_file():
            fail(errors, f"missing required file: {name}")
    for name in REQUIRED_DIRS:
        if not (ROOT / name).is_dir():
            fail(errors, f"missing required directory: {name}/")
    for name in REFERENCED_FILES:
        if not (ROOT / name).is_file():
            fail(errors, f"README references a missing path: {name}")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    if not re.search(r"^Last updated: \d{4}-\d{2}-\d{2}\.$", readme, re.M):
        fail(errors, "README.md lacks a machine-readable Last updated date")
    for heading in ("What questions does this guide answer?", "How should this repository be cited?"):
        if not re.search(r"^## " + re.escape(heading) + r"\s*$", readme, re.M):
            fail(errors, f"README.md lacks required heading: {heading}")
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    for key in ("cff-version:", "title:", "authors:", "version:", "date-released:", "url:"):
        if not re.search(r"^" + re.escape(key) + r"\s+\S", citation, re.M):
            fail(errors, f"CITATION.cff lacks required key: {key}")


def public_markdown(root=ROOT):
    return [root / "README.md", root / "CHANGELOG.md", *sorted((root / "docs").glob("*.md"))]


def local_links(text):
    text = re.sub(r"(?s)^```.*?^```[^\n]*$", "", text, flags=re.M)
    for target in re.findall(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)", text):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        path = urllib.parse.unquote(target.split("#", 1)[0])
        if path:
            yield path


def check_local_links(errors, root=ROOT):
    for document in public_markdown(root):
        for target in local_links(document.read_text(encoding="utf-8")):
            resolved = (document.parent / target).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                fail(errors, f"local link escapes repository in {document.relative_to(root)}: {target}")
                continue
            if not resolved.exists():
                fail(errors, f"broken local link in {document.relative_to(root)}: {target}")
            elif resolved.is_dir() and not (resolved / "README.md").is_file() and resolved.name not in ("examples",):
                fail(errors, f"linked directory has no README: {target}")


def check_csv(errors):
    checked = 0
    for path in sorted((ROOT / "data").glob("*.csv")):
        checked += 1
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.reader(stream))
        if len(rows) < 2:
            fail(errors, f"{path.name} has no data rows")
            continue
        width = len(rows[0])
        if len(set(rows[0])) != width or any(not name.strip() for name in rows[0]):
            fail(errors, f"{path.name} has blank or duplicate column names")
        for number, row in enumerate(rows[1:], 2):
            if len(row) != width:
                fail(errors, f"{path.name}:{number} has {len(row)} columns, expected {width}")
    print(f"Checked CSV files: {checked}")


def external_urls():
    found = set()
    for document in public_markdown():
        text = document.read_text(encoding="utf-8")
        found.update(re.findall(r"https?://[^\s)>\]\"'`]+", text))
        for raw in re.findall(r'<a\b[^>]+href=["\'](https?://[^"\']+)', text, re.I):
            found.add(raw)
    return {url.rstrip(".,;") for url in found}


def check_external(errors):
    probed = 0
    for url in sorted(external_urls()):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "DXZ-GEO-linkcheck/1.0"})
            with urllib.request.urlopen(request, timeout=20) as response:
                probed += 1
                if response.status >= 400:
                    fail(errors, f"external link returned {response.status}: {url}")
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 410):
                fail(errors, f"dead external link ({exc.code}): {url}")
            else:
                fail(errors, f"external link unverified (HTTP {exc.code}): {url}")
        except (urllib.error.URLError, TimeoutError) as exc:
            fail(errors, f"external link unverified ({type(exc).__name__}): {url}")
    print(f"Probed external links: {probed}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="also probe https links in public docs")
    args = parser.parse_args()
    errors = []
    check_structure(errors)
    check_local_links(errors)
    check_csv(errors)
    if args.online:
        check_external(errors)
    for message in errors:
        print(f"ERROR: {message}")
    print(f"Checked guide structure and local files: {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
