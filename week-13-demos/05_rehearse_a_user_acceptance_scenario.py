"""Demo 5: Check a user workflow and state changes."""

# PROBLEM
# Rehearse adding, rejecting, and resetting scores as a user would in the week 12 tracker.
# This console model checks state changes; it does not test the actual GUI or its usability.
#
# INPUTS: Scripted valid and invalid entries followed by reset.
# OUTPUTS: Workflow checks and instructions for a live UI exercise.
#
# PLAN (PSEUDOCODE)
# 1. Add two valid scores.
# 2. Reject invalid entries without changing the data.
# 3. Reset and verify the next entry starts a fresh list.

def add_score(scores, text):
    """Validate before mutating; return feedback for the caller."""
    try:
        score = int(text)
    except ValueError:
        return "Enter a whole number."
    if not 0 <= score <= 100:
        return "Use a score from 0 to 100."
    scores.append(score)
    return "Score added."


def main():
    scores = []
    assert add_score(scores, "70") == "Score added."
    assert add_score(scores, "90") == "Score added."
    assert scores == [70, 90]
    assert sum(scores) / len(scores) == 80
    assert add_score(scores, "oops") == "Enter a whole number."
    assert add_score(scores, "101") == "Use a score from 0 to 100."
    assert scores == [70, 90], "Invalid entries must not change the list"
    scores.clear()
    assert scores == []
    assert add_score(scores, "0") == "Score added."
    assert scores == [0]
    print("PASS: add, reject without changes, reset, and add again.")
    print("Now repeat this scenario in week-12-demos/05_build_a_score_tracker.py.")
    print("Observe labels, keyboard navigation, correction, and feedback with a volunteer.")


if __name__ == "__main__":
    main()

# DESK CHECK
# The scripted scenario passes; the README provides the separate live user-testing exercise.
#
# TRY IT: Move scores.append above the range check and observe the unwanted state change.
# DISCUSS: What can observing a user reveal that automated checks cannot?
