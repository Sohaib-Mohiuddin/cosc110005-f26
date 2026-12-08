"""Demo 4: Keep a test for a previously discovered bug."""

# PROBLEM
# Prevent a search display from mistaking a match at index zero for a missing item.
#
# INPUTS: Lists and target strings.
# OUTPUTS: Regression test results.
#
# PLAN (PSEUDOCODE)
# 1. Search for the first matching index.
# 2. Compare the index with None explicitly.
# 3. Test index zero, later matches, missing values, and an empty list.

import unittest


def find_index(items, target):
    for index in range(len(items)):
        if items[index] == target:
            return index
    return None


def search_message(items, target):
    position = find_index(items, target)
    # The old bug used `if not position`, treating a valid zero as missing.
    if position is None:
        return "Not found"
    return f"Found at index {position}"


class SearchRegressionTests(unittest.TestCase):
    def test_first_element(self):
        self.assertEqual(search_message(["pen", "book"], "pen"), "Found at index 0")

    def test_later_element(self):
        self.assertEqual(search_message(["pen", "book"], "book"), "Found at index 1")

    def test_missing_item(self):
        self.assertEqual(search_message(["pen"], "bag"), "Not found")

    def test_empty_list(self):
        self.assertEqual(search_message([], "pen"), "Not found")

    def test_first_duplicate(self):
        self.assertEqual(find_index(["pen", "pen"], "pen"), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# DESK CHECK
# All five tests pass; the first-element case preserves the fix for the original bug.
#
# TRY IT: Temporarily use if not position: in search_message and observe the failing test.
# DISCUSS: Why keep the regression test after fixing the bug?
