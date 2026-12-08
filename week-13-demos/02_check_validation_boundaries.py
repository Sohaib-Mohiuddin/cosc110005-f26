"""Demo 2: Test valid, invalid, and boundary inputs."""

# PROBLEM
# Check the score-entry contract from the GUI weeks without opening a window.
#
# INPUTS: Valid and invalid score strings.
# OUTPUTS: Checks proving acceptance or rejection.
#
# PLAN (PSEUDOCODE)
# 1. Define the score parser.
# 2. Assert accepted boundary and ordinary values.
# 3. Require ValueError for invalid inputs.

def parse_score(text):
    score = int(text)
    if not 0 <= score <= 100:
        raise ValueError("Score must be from 0 to 100.")
    return score


def main():
    for text, expected in [("0", 0), ("100", 100), (" 50 ", 50)]:
        actual = parse_score(text)
        assert actual == expected, f"Expected {expected}, got {actual}"
        print(f"PASS accepted: {text!r}")
    for text in ["-1", "101", "", "abc", "3.5"]:
        try:
            parse_score(text)
        except ValueError:
            print(f"PASS rejected: {text!r}")
        else:
            raise AssertionError(f"Expected rejection for {text!r}")
    print("All validation checks passed.")


if __name__ == "__main__":
    main()

# DESK CHECK
# Three accepted cases and five rejected cases pass, including both ends of the range.
#
# TRY IT: Change <= 100 to < 100 and see which check catches the regression.
# DISCUSS: Why use explicit validation in application code and assertions in these tests?
