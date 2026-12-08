"""Pure score rules shared by the week 12 tracker and week 13 tests."""


def parse_score(text):
    """Return an integer score from 0 to 100; otherwise raise ValueError."""
    try:
        score = int(text)
    except ValueError:
        raise ValueError("Enter a whole-number score.") from None
    if not 0 <= score <= 100:
        raise ValueError("Score must be from 0 to 100.")
    return score



def average_score(scores):
    """Return None when empty, otherwise the arithmetic mean."""
    if len(scores) == 0:
        return None
    return sum(scores) / len(scores)
