"""Demo 1: Review data conversion and boundary decisions."""

# PROBLEM
# Calculate an example printing charge: the first ten pages cost 10 cents each;
# additional pages cost 5 cents each. This is a practice problem, not an exam question.
#
# INPUTS: A whole-number page count from 0 to 1000.
# OUTPUTS: A charge in dollars or validation feedback.
#
# PLAN (PSEUDOCODE)
# 1. Convert and validate the page count.
# 2. Apply the first-tier and additional-page rates.
# 3. Display the result to two decimal places.

def printing_cost_cents(pages):
    """Return the charge; assume an integer page count from 0 to 1000."""
    if pages <= 10:
        return pages * 10
    return 10 * 10 + (pages - 10) * 5


def main():
    try:
        pages = int(input("Pages to print (0-1000): "))
    except ValueError:
        print("Enter a whole number.")
        return
    if not 0 <= pages <= 1000:
        print("Choose a page count from 0 to 1000.")
        return
    print(f"Printing charge: ${printing_cost_cents(pages) / 100:.2f}")


if __name__ == "__main__":
    main()

# DESK CHECK
# 0 pages costs $0.00; 10 costs $1.00; 11 costs $1.05; 15 costs $1.25.
#
# TRY IT: Test both range limits, both pricing tiers, text, and a negative value.
# DISCUSS: Why does multiplying all 15 pages by 5 cents violate the stated rule?
