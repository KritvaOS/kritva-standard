# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
"""Tests for scripts/records/check_document_ids.py (fixtures only)."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "records"))
import check_document_ids as C  # noqa: E402


def doc(cell):
    return "# T\n\n| Field | Value |\n|---|---|\n| Document ID | %s |\n" % cell


class Claims(unittest.TestCase):
    def test_a_cell_that_starts_with_an_id_declares_it(self):
        self.assertEqual(C.claims(doc("KSTD-GOV-001")), ({"KSTD-GOV-001"}, set()))
        self.assertEqual(C.claims(doc("`KSTD-SW-001` (draft)")), ({"KSTD-SW-001"}, set()))

    def test_a_proposed_id_is_a_proposal(self):
        self.assertEqual(C.claims(doc("Not allocated (KSTD-GOV-009 proposed if adopted)")), (set(), {"KSTD-GOV-009"}))

    def test_a_mention_claims_nothing(self):
        self.assertEqual(C.claims(doc("Supporting material for KSTD-GOV-006")), (set(), set()))


class Problems(unittest.TestCase):
    def test_distinct_ids_pass(self):
        self.assertEqual(C.problems({"a.md": doc("KSTD-GOV-001"), "b.md": doc("KSTD-GOV-002")}), [])

    def test_one_file_may_repeat_its_own_id(self):
        self.assertEqual(C.problems({"a.md": doc("KSTD-GOV-001") + doc("KSTD-GOV-001")}), [])

    def test_two_files_declaring_one_id_fail(self):
        out = C.problems({"a.md": doc("KSTD-GOV-001"), "b.md": doc("KSTD-GOV-001 (copy)")})
        self.assertEqual(out, ["KSTD-GOV-001 is declared by a.md, b.md"])

    def test_a_proposal_for_a_declared_id_fails(self):
        out = C.problems({"a.md": doc("KSTD-GOV-006"), "b.md": doc("Not allocated (KSTD-GOV-006 proposed if adopted)")})
        self.assertEqual(out, ["KSTD-GOV-006 is proposed by b.md but declared by a.md"])

    def test_two_proposals_for_one_id_fail(self):
        p = doc("Not allocated (KSTD-GOV-008 proposed)")
        self.assertEqual(C.problems({"a.md": p, "b.md": p}), ["KSTD-GOV-008 is proposed by a.md, b.md"])


class Main(unittest.TestCase):
    def repo(self, files):
        d = Path(tempfile.mkdtemp())
        for name, text in files.items():
            (d / name).write_text(text, encoding="utf-8")
        subprocess.run(["git", "init", "-q", str(d)], check=True)
        subprocess.run(["git", "-C", str(d), "add", "."], check=True)
        return d

    def test_exit_codes(self):
        self.assertEqual(C.main(["--root", str(self.repo({"a.md": doc("KSTD-GOV-001")}))]), 0)
        bad = {"a.md": doc("KSTD-GOV-001"), "b.md": doc("KSTD-GOV-001")}
        self.assertEqual(C.main(["--root", str(self.repo(bad))]), 1)
        self.assertEqual(C.main(["--root", tempfile.mkdtemp()]), 2)


if __name__ == "__main__":
    unittest.main()
