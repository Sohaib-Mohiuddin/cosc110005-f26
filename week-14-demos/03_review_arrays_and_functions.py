"""Demo 3: Review list processing and function contracts."""

# PROBLEM
# Find the first highest score and its position without modifying the input.
#
# INPUTS: A possibly empty list of numeric scores.
# OUTPUTS: A highest-score report or a no-scores message.
#
# PLAN (PSEUDOCODE)
# 1. Return None for an empty list.
# 2. Track the best index while scanning.
# 3. Report the score at the returned index.

def highest_score_index(scores):
    """Return the first maximum's index, or None for an empty list."""
    if len(scores) == 0:
        return None
    best_index = 0
    for index in range(1, len(scores)):
        if scores[index] > scores[best_index]:
            best_index = index
    return best_index


if __name__ == "__main__":
    scores = [85, 95, 70, 95]
    index = highest_score_index(scores)
    if index is None:
        print("No scores available.")
    else:
        print(f"First highest score: {scores[index]} at index {index}")
    assert highest_score_index([]) is None
    assert highest_score_index([0]) == 0
    assert highest_score_index([85, 95, 70, 95]) == 1

# DESK CHECK
# The first 95 is at index 1. All three self-checks pass.
#
# TRY IT: Change > to >= and explain how duplicate maximum scores change the result.
# DISCUSS: Why does the contract specify the first maximum?
