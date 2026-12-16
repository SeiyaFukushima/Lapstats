#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Seiya Fukushima
# SPDX-License-Identifier: BSD-3-Clause

import os
import subprocess
import sys
import unittest

COMMAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lapstat")


def run_lapstat(text):
    return subprocess.run(
        [sys.executable, COMMAND],
        input=text,
        capture_output=True,
        text=True,
    )


class TestLapstat(unittest.TestCase):

    def test_lap_times(self):
        result = run_lapstat("91.122\n90.342\n92.093\n")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "90.34\n92.09\n91.19\n")

    def test_single_lap(self):
        result = run_lapstat("90.000\n")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "90.00\n90.00\n90.00\n")

    def test_blank_line_is_ignored(self):
        result = run_lapstat("91.122\n\n90.342\n")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "90.34\n91.12\n90.73\n")

    def test_invalid_input(self):
        result = run_lapstat("invalid\n")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("Invalid lap time", result.stderr)

    def test_not_a_positive_number(self):
        for text in ["nan\n", "inf\n", "-90.0\n", "0\n", "1:30.000\n"]:
            with self.subTest(text=text):
                result = run_lapstat(text)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")

    def test_empty_input(self):
        result = run_lapstat("")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("No lap times entered", result.stderr)


if __name__ == "__main__":
    unittest.main()
