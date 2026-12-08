"""Demo 3: Organize checks with the standard test framework."""

# PROBLEM
# Test a list-average function including empty, zero, and fractional results.
#
# INPUTS: Lists supplied by independent test methods.
# OUTPUTS: A unittest report.
#
# PLAN (PSEUDOCODE)
# 1. Define the function to test.
# 2. Group checks in a TestCase subclass.
# 3. Run the framework when the file is executed.

import unittest


def average_score(scores):
    if len(scores) == 0:
        return None
    return sum(scores) / len(scores)


# A class groups related tests. unittest calls each method named test_*.
# self lets each method use the framework's assertion helpers.
class AverageScoreTests(unittest.TestCase):
    def test_empty_list(self):
        self.assertIsNone(average_score([]))

    def test_single_zero(self):
        self.assertEqual(average_score([0]), 0)

    def test_ordinary_scores(self):
        self.assertEqual(average_score([70, 80, 90]), 80)

    def test_fractional_average(self):
        self.assertAlmostEqual(average_score([1, 2, 2]), 5 / 3)

    def test_input_is_unchanged(self):
        scores = [70, 90]
        average_score(scores)
        self.assertEqual(scores, [70, 90])


if __name__ == "__main__":
    unittest.main(verbosity=2)

# DESK CHECK
# The framework reports five tests and OK. Failures identify the test that failed.
#
# TRY IT: Return 0 for empty input and run again; then restore the implementation.
# DISCUSS: How do named test cases make failures easier to locate?
