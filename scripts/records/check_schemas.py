#!/usr/bin/env python3
# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
"""Validate this repository's own JSON Schemas and examples.

  check_schemas.py [--root DIR]

Checks, and nothing more:
  1. every tracked *.schema.json parses, declares the JSON Schema Draft 2020-12 dialect and is valid
     against that metaschema;
  2. no two schemas share an $id;
  3. every $ref in every schema resolves (relative refs against the schema's $id, or its file when it
     has none; fragments are followed);
  4. every <dir>/examples/<NAME>.example.json names a schema <dir>/schemas/<name>.schema.json (NAME in
     upper case with underscores, name in lower case with hyphens) and is valid against it, with format
     assertion on. An example with no matching schema fails, so no example goes unvalidated.

Format assertion needs the jsonschema package's date-time checker, which exists only when the optional
rfc3339-validator package is installed. Without it a timestamp with no timezone passes silently, so this
script refuses to run (exit 2) unless that checker is present.

A PASS shows only that these structural checks passed. It does not show that a schema says what its
standard intends or that anything is approved.
Exit 0 if every check passes, 1 if any fails, 2 on a missing dependency or usage error.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

DIALECT = "https://json-schema.org/draft/2020-12/schema"


class MissingDependency(Exception):
    """A package the check needs is not installed (exit 2)."""


def _dependencies():
    try:
        import jsonschema
        import referencing
    except ImportError as e:
        raise MissingDependency(f"{e.name} is not installed; install scripts/records/requirements-ci.txt") from None
    if "date-time" not in jsonschema.Draft202012Validator.FORMAT_CHECKER.checkers:
        raise MissingDependency("no date-time format checker (rfc3339-validator is not installed); "
                                "format assertion would be skipped")
    return jsonschema, referencing


def tracked(root, pattern):
    """Files tracked by git under root that match pattern; all matching files when root is not a git work tree."""
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", pattern],
                         capture_output=True, text=True, check=False)
    if out.returncode == 0:
        return sorted(root / p for p in out.stdout.split("\0") if p)
    return sorted(p for p in root.rglob(pattern.replace("**/", "")) if ".git" not in p.parts)


def schema_for(example):
    name = example.name[: -len(".example.json")].lower().replace("_", "-")
    return example.parent.parent / "schemas" / f"{name}.schema.json"


def refs(node):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "$ref" and isinstance(v, str):
                yield v
            else:
                yield from refs(v)
    elif isinstance(node, list):
        for v in node:
            yield from refs(v)


def check(root):
    jsonschema, referencing = _dependencies()
    from referencing.jsonschema import DRAFT202012

    problems, schemas, ids = [], {}, {}
    rel = lambda p: p.relative_to(root).as_posix()
    for path in tracked(root, "**/*.schema.json"):
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            problems.append(f"{rel(path)}: does not parse: {e}")
            continue
        if not isinstance(doc, dict) or doc.get("$schema") != DIALECT:
            problems.append(f"{rel(path)}: $schema is not {DIALECT}")
            continue
        try:
            jsonschema.Draft202012Validator.check_schema(doc)
        except jsonschema.SchemaError as e:
            problems.append(f"{rel(path)}: not a valid Draft 2020-12 schema: {e.message}")
            continue
        uri = doc.get("$id") or path.resolve().as_uri()
        if uri in ids:
            problems.append(f"{rel(path)}: $id {uri} is also used by {rel(ids[uri])}")
            continue
        ids[uri] = path
        schemas[path] = (uri, doc)

    registry = referencing.Registry().with_resources(
        (uri, DRAFT202012.create_resource(doc)) for uri, doc in schemas.values())
    for path, (uri, doc) in schemas.items():
        resolver = registry.resolver(base_uri=uri)
        for ref in sorted(set(refs(doc))):
            try:
                resolver.lookup(ref)
            except referencing.exceptions.Unresolvable as e:
                problems.append(f"{rel(path)}: $ref {ref} does not resolve ({type(e).__name__})")

    examples = tracked(root, "**/examples/*.example.json")
    for path in examples:
        target = schema_for(path)
        if target not in schemas:
            problems.append(f"{rel(path)}: no valid schema at {rel(target)}")
            continue
        try:
            instance = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            problems.append(f"{rel(path)}: does not parse: {e}")
            continue
        validator = jsonschema.Draft202012Validator(schemas[target][1], registry=registry,
                                                    format_checker=jsonschema.Draft202012Validator.FORMAT_CHECKER)
        try:
            errors = sorted(validator.iter_errors(instance), key=lambda e: list(e.absolute_path))
        except referencing.exceptions.Unresolvable as e:
            problems.append(f"{rel(path)}: a $ref in {rel(target)} does not resolve ({type(e).__name__})")
            continue
        seen = []  # one line per place and message; a schema can report the same error twice (allOf, $ref)
        for err in errors:
            line = f"{rel(path)}: {'/'.join(str(p) for p in err.absolute_path) or '(root)'}: {err.message}"
            if line not in seen:
                seen.append(line)
        problems.extend(seen)
    return problems, len(schemas), len(examples)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[2]))
    a = ap.parse_args(argv)
    try:
        problems, n_schemas, n_examples = check(Path(a.root).resolve())
    except MissingDependency as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    for p in problems:
        print(f"FAIL {p}", file=sys.stderr)
    print(f"schemas: {n_schemas} valid, examples: {n_examples} checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
