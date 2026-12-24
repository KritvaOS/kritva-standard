#!/usr/bin/env python3
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
"""Check that no KSTD document ID belongs to more than one document.

  check_document_ids.py [--root DIR]

A document names its ID in a header row "| Document ID | ... |" of a tracked Markdown file. In that cell:
  declared  the cell starts with the ID (optionally in backticks), e.g. "KSTD-GOV-001" or
            "KSTD-GOV-006 (Owner-confirmed identifier; ...)": the file is that document;
  proposed  the cell does not start with an ID but says "proposed", e.g. "Not allocated (KSTD-GOV-007
            proposed if adopted)": every KSTD ID in it is proposed for that file.
A cell that mentions an ID without declaring or proposing it (e.g. "Supporting material for KSTD-GOV-006")
claims nothing.

Fails (exit 1) when one ID is declared by two files, proposed by two files, or proposed by one file and
declared by another (GOVERNANCE.md: document IDs are never renumbered or reused). One file may name its own ID
in several rows. Exit 2 on usage errors. Reads files only. Standard library only.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ID = re.compile(r"\bKSTD-[A-Z]+-\d{3}\b")
ROW = re.compile(r"^\|\s*Document ID\s*\|([^|]*)\|", re.M)
DECLARED = re.compile(r"^\s*`?(KSTD-[A-Z]+-\d{3})\b")


def claims(text):
    """(declared IDs, proposed IDs) named in the "Document ID" rows of one Markdown text."""
    declared, proposed = set(), set()
    for cell in ROW.findall(text):
        m = DECLARED.match(cell)
        if m:
            declared.add(m.group(1))
        elif "proposed" in cell.lower():
            proposed.update(ID.findall(cell))
    return declared, proposed


def problems(files):
    """Problems over {path: text}, sorted."""
    declared, proposed = {}, {}
    for path, text in files.items():
        d, p = claims(text)
        for i in d:
            declared.setdefault(i, set()).add(path)
        for i in p:
            proposed.setdefault(i, set()).add(path)
    out = []
    for i, paths in sorted(declared.items()):
        if len(paths) > 1:
            out.append("%s is declared by %s" % (i, ", ".join(sorted(paths))))
    for i, paths in sorted(proposed.items()):
        if len(paths) > 1:
            out.append("%s is proposed by %s" % (i, ", ".join(sorted(paths))))
        others = declared.get(i, set()) - paths
        if others:
            out.append("%s is proposed by %s but declared by %s" % (i, ", ".join(sorted(paths)), ", ".join(sorted(others))))
    return out


def markdown_files(root):
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "*.md"], capture_output=True, check=True)
    return {p: (root / p).read_text(encoding="utf-8") for p in out.stdout.decode("utf-8").split("\0") if p}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check that no KSTD document ID belongs to more than one document.")
    ap.add_argument("--root", type=Path, default=ROOT)
    args = ap.parse_args(argv)
    try:
        files = markdown_files(args.root)
    except (OSError, subprocess.CalledProcessError) as exc:
        print("check_document_ids: %s" % exc, file=sys.stderr)
        return 2
    found = problems(files)
    for line in found:
        print("DUPLICATE " + line)
    n = len({i for t in files.values() for i in claims(t)[0]})
    print("document IDs: %d declared, %d problem(s)" % (n, len(found)))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
