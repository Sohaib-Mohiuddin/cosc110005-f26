"""Demo 2: Review loop termination and accumulated results."""

# PROBLEM
# Count days needed to reach a study-minute target with a fixed daily contribution.
#
# INPUTS: A nonnegative target and a positive daily contribution.
# OUTPUTS: Day-by-day totals and days needed.
#
# PLAN (PSEUDOCODE)
# 1. Validate values before looping.
# 2. Initialize days and completed minutes.
# 3. Repeat until the target is reached or exceeded.

def days_to_target(target, daily_minutes):
    """Return days needed; raise ValueError for invalid progress settings."""
    if target < 0 or daily_minutes <= 0:
        raise ValueError("Use a nonnegative target and positive daily minutes.")
    days = 0
    completed = 0
    while completed < target:
        days = days + 1
        completed = completed + daily_minutes
        print(f"Day {days}: {completed} minutes")
    return days


if __name__ == "__main__":
    print(f"Days needed: {days_to_target(100, 30)}")

# DESK CHECK
# Totals are 30, 60, 90, 120; the result is 4 days. A zero target needs zero days.
#
# TRY IT: Try (90, 30), (0, 30), and (100, 0). Explain the last error.
# DISCUSS: Why is completed != target an unsafe loop condition here?
