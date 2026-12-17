# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
"""Tests for scripts/records/check_schemas.py: the repository passes, and each rule rejects a bad input."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "records" / "check_schemas.py"
sys.path.insert(0, str(SCRIPT.parent))
import check_schemas as C  # noqa: E402

try:
    C._dependencies()
    MISSING = None
except C.MissingDependency as e:  # the CI workflow installs the pinned packages and runs the script, which exits 2 here
    MISSING = str(e)
needs_deps = unittest.skipIf(MISSING, f"skipped: {MISSING}")

D = C.DIALECT
BASE = "https://example.invalid/s/"
ITEM = {"$schema": D, "$id": BASE + "item.schema.json", "type": "object", "required": ["at"],
        "properties": {"at": {"type": "string", "format": "date-time"}}}
LIST = {"$schema": D, "$id": BASE + "list.schema.json", "type": "array", "items": {"$ref": "item.schema.json"}}


@needs_deps
class Rules(unittest.TestCase):
    def run_on(self, files):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            for name, doc in files.items():
                (d / name).parent.mkdir(parents=True, exist_ok=True)
                (d / name).write_text(doc if isinstance(doc, str) else json.dumps(doc), encoding="utf-8")
            return C.check(d)[0]

    def good(self, **extra):
        files = {"g/schemas/item.schema.json": ITEM, "g/schemas/list.schema.json": LIST,
                 "g/examples/LIST.example.json": [{"at": "2026-12-16T09:00:00Z"}]}
        files.update(extra)
        return files

    def test_good_tree_passes(self):
        self.assertEqual(self.run_on(self.good()), [])

    def test_unparsable_schema_fails(self):
        p = self.run_on(self.good(**{"g/schemas/bad.schema.json": "{"}))
        self.assertTrue(any("bad.schema.json: does not parse" in x for x in p), p)

    def test_wrong_dialect_fails(self):
        p = self.run_on(self.good(**{"g/schemas/old.schema.json": {"$schema": "http://json-schema.org/draft-07/schema#"}}))
        self.assertTrue(any("old.schema.json: $schema is not" in x for x in p), p)

    def test_invalid_schema_fails(self):
        p = self.run_on(self.good(**{"g/schemas/bad.schema.json": {"$schema": D, "type": 5}}))
        self.assertTrue(any("bad.schema.json: not a valid Draft 2020-12 schema" in x for x in p), p)

    def test_duplicate_id_fails(self):
        p = self.run_on(self.good(**{"h/schemas/item.schema.json": ITEM}))
        self.assertTrue(any("$id " + ITEM["$id"] + " is also used by" in x for x in p), p)

    def test_unresolvable_ref_fails(self):
        p = self.run_on(self.good(**{"g/schemas/list.schema.json": dict(LIST, items={"$ref": "missing.schema.json"})}))
        self.assertTrue(any("$ref missing.schema.json does not resolve" in x for x in p), p)

    def test_bad_fragment_ref_fails(self):
        p = self.run_on(self.good(**{"g/schemas/list.schema.json": dict(LIST, items={"$ref": "#/$defs/nope"})}))
        self.assertTrue(any("$ref #/$defs/nope does not resolve" in x for x in p), p)

    def test_example_without_schema_fails(self):
        p = self.run_on(self.good(**{"g/examples/ORPHAN.example.json": {}}))
        self.assertTrue(any("ORPHAN.example.json: no valid schema at g/schemas/orphan.schema.json" in x for x in p), p)

    def test_invalid_example_fails(self):
        p = self.run_on(self.good(**{"g/examples/LIST.example.json": [{}]}))
        self.assertTrue(any("LIST.example.json: 0: 'at' is a required property" in x for x in p), p)

    def test_timestamp_without_timezone_fails(self):
        # format assertion is on: this passes silently when rfc3339-validator is missing
        p = self.run_on(self.good(**{"g/examples/LIST.example.json": [{"at": "2026-12-16T09:00:00"}]}))
        self.assertTrue(any("is not a 'date-time'" in x for x in p), p)


@needs_deps
class Repository(unittest.TestCase):
    def test_repository_schemas_and_examples_pass(self):
        problems, n_schemas, n_examples = C.check(ROOT)
        self.assertEqual(problems, [])
        self.assertGreaterEqual(n_schemas, 8)
        self.assertGreaterEqual(n_examples, 2)

    def test_missing_date_time_checker_exits_2(self):
        # a stub jsonschema with no date-time checker stands in for one installed without rfc3339-validator
        with tempfile.TemporaryDirectory() as d:
            stub = Path(d) / "jsonschema.py"
            stub.write_text("class Draft202012Validator:\n    class FORMAT_CHECKER:\n        checkers = {}\n")
            code = f"import sys; sys.path.insert(0, {d!r}); sys.path.insert(0, {str(SCRIPT.parent)!r}); " \
                   "import check_schemas; sys.exit(check_schemas.main([]))"
            run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        self.assertEqual(run.returncode, 2, run.stderr)
        self.assertIn("rfc3339-validator is not installed", run.stderr)

    def test_cli_exit_code(self):
        run = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("0 problem(s)", run.stdout)


if __name__ == "__main__":
    unittest.main()
