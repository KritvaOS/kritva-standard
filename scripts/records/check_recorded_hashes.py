#!/usr/bin/env python3
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
"""Check every SHA-256 recorded in this repository's Markdown against the file it names (like sha256sum -c).

A record is one of:
  table row   a row whose first cell links a local file and which holds a backticked 64-hex value:
              | [readme/README_STANDARD.md](readme/README_STANDARD.md) | ... | `2af0...da1e` |
  inline      a local file, as a Markdown link or a backticked path, followed by "(SHA-256 `<hex>`" where <hex> is
              the full value or a prefix of at least 8 characters ending in an ellipsis:
              [X.md](X.md) (SHA-256 `6d24...7ee6`)      `common/contract/X.md` (SHA-256 `b57e24ba9771b0d1...`)
A link resolves against the Markdown file's folder; a backticked path against that folder, then the repository root.

Fails (exit 1) when a recorded value differs from the file's SHA-256, when the named file is missing, or when a
backticked 64-hex value in a Markdown file is bound to no file by the rules above (so no full hash goes unchecked).
Short prefixes that are not bound to a local file (for example hashes of copies in other repositories) are not checked.
Exit 2 on usage errors. Standard library only.

Usage: check_recorded_hashes.py [--root DIR] [--list]
  --list   print the bound full-length records as "<sha256>  <path>" lines for `sha256sum -c`, then exit 0
"""
import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path

HEX64 = re.compile(r"`([0-9a-f]{64})`")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s#]+)\)")
INLINE = re.compile(r"(?:\[[^\]]*\]\((?P<link>[^)\s#]+)\)|`(?P<code>[^`\s]+\.[A-Za-z0-9]+)`)\s*"
                    r"\(SHA-256 `(?P<hex>[0-9a-f]{64}|[0-9a-f]{8,63}(?:…|\.\.\.))`")
ELLIPSIS = ("…", "...")


def markdown_files(root):
    """Tracked Markdown files (git ls-files), or every *.md outside .git when git is not available."""
    try:
        out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "*.md"], capture_output=True, check=True)
        return sorted(root / p for p in out.stdout.decode("utf-8").split("\0") if p)
    except (OSError, subprocess.CalledProcessError):
        return sorted(p for p in root.rglob("*.md") if ".git" not in p.parts)


def resolve(root, doc, target, code):
    first = (doc.parent / target).resolve()
    if code and not first.is_file():
        alt = (root / target).resolve()
        if alt.is_file():
            return alt
    return first


def records(root, doc):
    """Yield (line, path, recorded value) bound in one Markdown file, and (line, value) for unbound full hashes."""
    bound, unbound = [], []
    for n, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
        used = set()
        for m in INLINE.finditer(line):
            target = m.group("link") or m.group("code")
            if re.match(r"^[a-z]+://", target):
                continue
            bound.append((n, resolve(root, doc, target, bool(m.group("code"))), m.group("hex")))
            used.add(m.group("hex"))
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else []
        first_link = LINK.search(cells[0]) if cells else None
        for value in HEX64.findall(line):
            if value in used:
                continue
            if first_link and not re.match(r"^[a-z]+://", first_link.group(1)):
                bound.append((n, resolve(root, doc, first_link.group(1), False), value))
            else:
                unbound.append((n, value))
    return bound, unbound


def check(root):
    """Return (lines to print, number of problems)."""
    out, bad = [], 0
    for doc in markdown_files(root):
        rel = doc.relative_to(root)
        bound, unbound = records(root, doc)
        for n, path, value in bound:
            where = f"{rel}:{n}"
            try:
                shown = path.relative_to(root)
            except ValueError:
                out.append(f"{where}: FAILED recorded file is outside the repository: {path}")
                bad += 1
                continue
            if not path.is_file():
                out.append(f"{where}: FAILED {shown}: file not found")
                bad += 1
                continue
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            prefix = value.rstrip(".…")
            ok = actual == value if len(value) == 64 else actual.startswith(prefix)
            if ok:
                out.append(f"{where}: {shown}: OK")
            else:
                out.append(f"{where}: {shown}: FAILED recorded {value} but the file's SHA-256 is {actual}")
                bad += 1
        for n, value in unbound:
            out.append(f"{rel}:{n}: FAILED SHA-256 {value} is recorded but names no local file")
            bad += 1
    return out, bad


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check recorded SHA-256 values against the files they name.")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--list", action="store_true", help="print full-length records in sha256sum -c format")
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2
    if a.list:
        for doc in markdown_files(root):
            for _, path, value in records(root, doc)[0]:
                if len(value) == 64 and path.is_relative_to(root):
                    print(f"{value}  {path.relative_to(root)}")
        return 0
    lines, bad = check(root)
    print("\n".join(lines))
    total = sum(1 for x in lines if ": OK" in x or "FAILED" in x)
    print(f"recorded hashes: {total} checked, {bad} failed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
