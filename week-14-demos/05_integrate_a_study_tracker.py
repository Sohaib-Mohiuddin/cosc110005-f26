"""Demo 5: Review a complete menu-driven program."""

# PROBLEM
# Record study sessions, summarize progress, and reset the current session list.
# Use this worked solution after students propose their own design; data is not saved.
#
# INPUTS: Menu choices and whole-number session lengths from 0 to 1440 minutes.
# OUTPUTS: Validation feedback and study summaries.
#
# PLAN (PSEUDOCODE)
# 1. Separate parsing, summary calculation, and presentation.
# 2. Keep session lengths in a list.
# 3. Repeat menu actions until exit, changing data only after validation.

def parse_minutes(text):
    """Return valid minutes or raise ValueError with a useful message."""
    try:
        minutes = int(text)
    except ValueError:
        raise ValueError("Enter a whole number of minutes.") from None
    if not 0 <= minutes <= 1440:
        raise ValueError("Minutes must be from 0 to 1440.")
    return minutes


def summarize_sessions(sessions):
    """Return (total, average); use None for an empty-list average."""
    if len(sessions) == 0:
        return 0, None
    total = sum(sessions)
    return total, total / len(sessions)


def display_summary(sessions):
    total, average = summarize_sessions(sessions)
    print(f"Sessions: {len(sessions)} | Total: {total} minutes")
    if average is None:
        print("No average yet.")
    else:
        print(f"Average: {average:.1f} minutes")


def main():
    sessions = []
    while True:
        print("\n1. Add session\n2. Show summary\n3. Reset sessions\n0. Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            try:
                minutes = parse_minutes(input("Session minutes (0-1440): "))
            except ValueError as error:
                print(error)
            else:
                sessions.append(minutes)
                print("Session added.")
        elif choice == "2":
            display_summary(sessions)
        elif choice == "3":
            sessions.clear()
            print("Sessions reset.")
        else:
            print("Choose 1, 2, 3, or 0.")


if __name__ == "__main__":
    main()

# DESK CHECK
# Add 20 and 40, then show summary: 2 sessions, 60 total, 30.0 average. Reset gives 0 sessions.
#
# TRY IT: Show an empty summary; reject text and -1; reset; add 0; exit.
# DISCUSS: Which functions could be reused by a GUI, and which are specific to the console?
