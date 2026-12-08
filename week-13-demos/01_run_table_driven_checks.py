"""Demo 1: Compare actual results with independent expectations."""

# PROBLEM
# Check a temperature conversion using known examples instead of eyeballing output.
#
# INPUTS: Celsius values and expected Fahrenheit values.
# OUTPUTS: A pass or fail line for each case.
#
# PLAN (PSEUDOCODE)
# 1. Define the conversion function.
# 2. Run each input with its expected result.
# 3. Count failures and raise an error if any check fails.

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def main():
    # Expected values come from known reference points, not the function under test.
    cases = [(0, 32), (100, 212), (-40, -40), (20, 68)]
    failures = 0
    for celsius, expected in cases:
        actual = celsius_to_fahrenheit(celsius)
        passed = abs(actual - expected) < 0.000001
        status = "PASS" if passed else "FAIL"
        print(f"{status}: input={celsius}, expected={expected}, actual={actual}")
        if not passed:
            failures = failures + 1
    if failures > 0:
        raise AssertionError(f"{failures} conversion checks failed")
    print("All conversion checks passed.")


if __name__ == "__main__":
    main()

# DESK CHECK
# All four cases pass. Changing + 32 to + 30 causes failures and a nonzero exit.
#
# TRY IT: Introduce the + 30 bug, observe the failures, and restore the correct formula.
# DISCUSS: Why should expected values be independent of the implementation?
