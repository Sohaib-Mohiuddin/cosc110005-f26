"""Demo 6: Import and test the real interface calculation code."""

# PROBLEM
# Test the exact parsing and average functions used by the week 12 score tracker.
# Only pure logic is imported, so these tests also run without a graphical desktop.
#
# INPUTS: Valid, invalid, empty, and boundary test cases.
# OUTPUTS: A unittest report for the production helper functions.
#
# PLAN (PSEUDOCODE)
# 1. Locate the neighbouring week 12 folder relative to this file.
# 2. Import its score utilities, without importing the GUI.
# 3. Test accepted inputs, rejected inputs, empty results, and data preservation.

from pathlib import Path
import sys
import unittest

# The week folders are teaching folders, not installable Python packages.
# Resolve from this file, so running from a different working directory works.
helper_folder = Path(__file__).resolve().parents[1] / "week-12-demos"
sys.path.insert(0, str(helper_folder))
from score_utils import average_score, parse_score


class TrackerRuleTests(unittest.TestCase):
    def test_valid_scores(self):
        for text, expected in [("0", 0), ("100", 100), (" 50 ", 50)]:
            with self.subTest(text=text):
                self.assertEqual(parse_score(text), expected)

    def test_invalid_scores(self):
        for text in ["", "abc", "3.5", "-1", "101"]:
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_score(text)

    def test_empty_average(self):
        self.assertIsNone(average_score([]))

    def test_zero_average(self):
        self.assertEqual(average_score([0]), 0)

    def test_fractional_average(self):
        self.assertAlmostEqual(average_score([70, 90, 0]), 160 / 3)

    def test_preserves_input(self):
        scores = [70, 90]
        self.assertEqual(average_score(scores), 80)
        self.assertEqual(scores, [70, 90])


if __name__ == "__main__":
    unittest.main(verbosity=2)

# DESK CHECK
# Six tests pass using score_utils.py, the same module the actual tracker imports.
# No Tkinter installation or window is needed for these logic tests.
#
# TRY IT: Change <= 100 to < 100 in week 12 score_utils.py, observe failure, and restore it.
# DISCUSS: What errors in layout or event wiring would still require GUI testing?
