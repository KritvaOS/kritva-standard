# Copyright (c) 2026 Kritva Robotics Private Limited.
# SPDX-License-Identifier: Apache-2.0
"""Tests for scripts/records/check_recorded_hashes.py, and the check over this repository's own records."""
import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "records" / "check_recorded_hashes.py"
sys.path.insert(0, str(SCRIPT.parent))
import check_recorded_hashes as C  # noqa: E402


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class Repository(unittest.TestCase):
    def test_every_recorded_hash_matches_its_file(self):
        lines, bad = C.check(ROOT)
        self.assertEqual(bad, 0, "\n".join(x for x in lines if "FAILED" in x))

    def test_the_proposed_contract_hash_is_checked(self):
        lines, _ = C.check(ROOT)
        self.assertTrue([x for x in lines if x.startswith("planning/ENGINEERING_CONTRACT_REVISION_NOTES.md:")
                         and "planning/ENGINEERING_CONTRACT.proposed.md" in x], lines)

    def test_cli_exit_code(self):
        res = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout)


class Rules(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "sub").mkdir()
        (self.root / "sub" / "a.md").write_text("alpha\n", encoding="utf-8")
        (self.root / "b.json").write_text("{}\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def run_doc(self, text, name="sub/README.md"):
        (self.root / name).write_text(text, encoding="utf-8")
        return C.check(self.root)

    def test_table_row_ok_and_mismatch(self):
        good = f"| [a.md](a.md) | src | `{sha('alpha' + chr(10))}` |\n"
        self.assertEqual(self.run_doc(good)[1], 0)
        self.assertEqual(self.run_doc(good.replace(sha("alpha\n"), "0" * 64))[1], 1)

    def test_inline_link_full_value(self):
        good = f"The file [a.md](a.md) (SHA-256 `{sha('alpha' + chr(10))}`) is proposed.\n"
        self.assertEqual(self.run_doc(good)[1], 0)
        self.assertEqual(self.run_doc(good.replace(sha("alpha\n"), "f" * 64))[1], 1)

    def test_inline_backticked_root_path_with_prefix(self):
        value = sha("{}\n")
        self.assertEqual(self.run_doc(f"See `b.json` (SHA-256 `{value[:16]}…`, pinned).\n")[1], 0)
        self.assertEqual(self.run_doc(f"See `b.json` (SHA-256 `{'0' * 16}…`, pinned).\n")[1], 1)

    def test_missing_file_fails(self):
        lines, bad = self.run_doc(f"| [gone.md](gone.md) | `{'a' * 64}` |\n")
        self.assertEqual(bad, 1)
        self.assertIn("file not found", "\n".join(lines))

    def test_full_hash_bound_to_no_file_fails(self):
        lines, bad = self.run_doc(f"The approved text has SHA-256 `{'c' * 64}`.\n")
        self.assertEqual(bad, 1)
        self.assertIn("names no local file", "\n".join(lines))

    def test_unbound_short_prefix_is_not_checked(self):
        self.assertEqual(self.run_doc("The source hashes were `24b8f693…` (another repository).\n")[1], 0)

    def test_list_mode_feeds_sha256sum(self):
        self.run_doc(f"| [a.md](a.md) | `{sha('alpha' + chr(10))}` |\n")
        res = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.root), "--list"],
                             capture_output=True, text=True, check=True)
        self.assertEqual(res.stdout, f"{sha('alpha' + chr(10))}  sub/a.md\n")


if __name__ == "__main__":
    unittest.main()
