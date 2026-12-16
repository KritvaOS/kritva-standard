# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
"""Schema $ids and template pointers name files that exist, and the MMR template follows MMR_STANDARD section 9."""
import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = "https://raw.githubusercontent.com/KritvaOS/kritva-standard/main/"


def tracked(pattern):
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z", "--", pattern],
                         capture_output=True, text=True, check=True).stdout
    return sorted(p for p in out.split("\0") if p)


class SchemaIds(unittest.TestCase):
    def test_repository_ids_name_the_schema_file(self):
        paths = tracked("*.schema.json")
        self.assertTrue(paths)
        for path in paths:
            sid = json.loads((ROOT / path).read_text(encoding="utf-8")).get("$id", "")
            if sid.startswith(RAW):
                with self.subTest(path=path):
                    self.assertEqual(sid[len(RAW):], path, f"{path}: $id names another path")


class Templates(unittest.TestCase):
    def test_schema_pointer_in_templates_exists(self):
        found = 0
        for path in tracked("*.template.yaml"):
            for line in (ROOT / path).read_text(encoding="utf-8").splitlines():
                m = re.match(r"#\s*Schema:\s*(\S+)", line)
                if m:
                    found += 1
                    with self.subTest(path=path):
                        self.assertTrue((ROOT / m.group(1)).is_file(), f"{path}: {m.group(1)} does not exist")
        self.assertGreater(found, 0)

    def test_mmr_template_dates_follow_section_9(self):
        # MMR_STANDARD section 9: an unknown due date is an explicit null with a note, never a stand-in value
        text = (ROOT / "common/governance/templates/MMR_REPORT.template.md").read_text(encoding="utf-8")
        rows = [ln for ln in text.splitlines() if ln.startswith("| `<ID>`")]
        self.assertEqual(len(rows), 2)
        for row in rows:
            with self.subTest(row=row):
                self.assertNotIn("UNKNOWN", row)
                self.assertIn("null", row)


if __name__ == "__main__":
    unittest.main()
