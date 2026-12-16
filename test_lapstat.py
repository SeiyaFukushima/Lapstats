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


if __name__ == "__main__":
    unittest.main()
