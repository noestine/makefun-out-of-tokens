#!/usr/bin/env python3
"""Tests for main.py — Out of Tokens, Mid-Sentence (make.fun entry).

The program writes exactly one line to /output/entry.txt:
a one-line error message an AI agent shows when it runs out of
tokens mid-sentence. The gate requires UTF-8 text of 1-140
characters, not only whitespace, a single line.

Run:  python3.13 -m unittest discover -s tests -v
"""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import main as entry

REPO_ROOT = os.path.join(os.path.dirname(__file__), "..")
MAIN_PY = os.path.join(REPO_ROOT, "main.py")


class TestLineShape(unittest.TestCase):
    """The entry line itself must satisfy the gate."""

    def test_length_within_1_to_140_chars(self):
        self.assertGreaterEqual(len(entry.LINE), 1)
        self.assertLessEqual(len(entry.LINE), 140)

    def test_single_line_no_newline_or_carriage_return(self):
        self.assertNotIn("\n", entry.LINE)
        self.assertNotIn("\r", entry.LINE)

    def test_not_empty_and_not_only_whitespace(self):
        self.assertTrue(entry.LINE)
        self.assertTrue(entry.LINE.strip())

    def test_valid_utf8(self):
        raw = entry.LINE.encode("utf-8")
        self.assertEqual(raw.decode("utf-8"), entry.LINE)

    def test_no_leading_or_trailing_whitespace(self):
        self.assertEqual(entry.LINE, entry.LINE.strip())


class TestWriteEntry(unittest.TestCase):
    """write_entry() writes exactly the line, and validates its input."""

    def test_writes_exactly_one_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            entry.write_entry(path)
            with open(path, "rb") as fh:
                raw = fh.read()
            text = raw.decode("utf-8")
            self.assertEqual(text, entry.LINE)
            self.assertEqual(text.splitlines(), [entry.LINE])

    def test_creates_missing_output_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "deep", "entry.txt")
            entry.write_entry(path)
            self.assertTrue(os.path.isfile(path))

    def test_rejects_empty_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            with self.assertRaises(ValueError):
                entry.write_entry(path, text="")
            self.assertFalse(os.path.exists(path))

    def test_rejects_whitespace_only_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            with self.assertRaises(ValueError):
                entry.write_entry(path, text="   \n")
            self.assertFalse(os.path.exists(path))

    def test_rejects_over_limit_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            with self.assertRaises(ValueError):
                entry.write_entry(path, text="x" * 141)
            self.assertFalse(os.path.exists(path))

    def test_accepts_exactly_140_chars(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            entry.write_entry(path, text="y" * 140)
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(len(fh.read()), 140)

    def test_rejects_multiline_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            with self.assertRaises(ValueError):
                entry.write_entry(path, text="first\nsecond")
            self.assertFalse(os.path.exists(path))

    def test_deterministic_two_runs_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "first.txt")
            second = os.path.join(tmp, "second.txt")
            entry.write_entry(first)
            entry.write_entry(second)
            with open(first, "rb") as fh:
                a = fh.read()
            with open(second, "rb") as fh:
                b = fh.read()
            self.assertEqual(a, b)


class TestCommandLine(unittest.TestCase):
    """Running `python3 main.py` end to end, no crash."""

    def _run_main(self, out_path):
        env = dict(os.environ, ENTRY_OUTPUT=out_path)
        return subprocess.run(
            [sys.executable, MAIN_PY],
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def test_script_exits_zero_and_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            result = self._run_main(path)
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), entry.LINE)

    def test_default_output_path_is_output_entry_txt(self):
        self.assertEqual(entry.DEFAULT_OUTPUT, "/output/entry.txt")

    def test_unwritable_output_fails_gracefully_no_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            # A directory where the file should go: opening a directory
            # for writing fails, and the program must not crash with a
            # traceback.
            result = self._run_main(tmp)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
