"""Demo 4: Use tests to distinguish a bug from a valid edge case."""

# PROBLEM
# Check a study-session summary for empty, zero, and threshold values.
#
# INPUTS: Lists of nonnegative integer session lengths.
# OUTPUTS: A unittest report.
#
# PLAN (PSEUDOCODE)
# 1. Calculate total minutes and count sessions of at least 30 minutes.
# 2. Return both results as a tuple.
# 3. Test the threshold and check that the original list stays unchanged.

import unittest


def summarize_sessions(minutes):
    """Return (total, target_count); assume nonnegative integer minutes."""
    total = 0
    target_count = 0
    for value in minutes:
        total = total + value
        if value >= 30:
            target_count = target_count + 1
    return total, target_count


class SessionSummaryTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(summarize_sessions([]), (0, 0))

    def test_threshold(self):
        self.assertEqual(summarize_sessions([29, 30, 31]), (90, 2))

    def test_zero(self):
        self.assertEqual(summarize_sessions([0]), (0, 0))

    def test_does_not_change_input(self):
        minutes = [20, 45]
        self.assertEqual(summarize_sessions(minutes), (65, 1))
        self.assertEqual(minutes, [20, 45])


if __name__ == "__main__":
    unittest.main(verbosity=2)

# DESK CHECK
# Four tests pass. The [29, 30, 31] case verifies that exactly 30 qualifies.
#
# TRY IT: Change >= to >, run the tests, explain the failure, and repair it.
# DISCUSS: How do the requirements determine whether an edge case is a bug?
