"""Demo 6: Schedule short callbacks without blocking the interface."""

# PROBLEM
# Run a five-second practice countdown that can be cancelled or restarted.
#
# INPUTS: Start and Cancel button clicks.
# OUTPUTS: An updated countdown label while the window remains responsive.
#
# PLAN (PSEUDOCODE)
# 1. Track remaining seconds and any scheduled callback.
# 2. Use after() to schedule the next tick.
# 3. Cancel pending work before restart, cancel, or window close.

import tkinter as tk
from tkinter import ttk


def main():
    root = tk.Tk()
    root.title("Practice countdown")
    frame = ttk.Frame(root, padding=20)
    frame.grid()
    remaining = 0
    pending_callback = None
    status = tk.StringVar(value="Start a five-second countdown.")

    def cancel_pending():
        nonlocal pending_callback
        if pending_callback is not None:
            root.after_cancel(pending_callback)
            pending_callback = None

    def tick():
        nonlocal remaining, pending_callback
        pending_callback = None  # The scheduled callback is now running.
        remaining = remaining - 1
        if remaining == 0:
            status.set("Time is up!")
        else:
            status.set(f"Seconds remaining: {remaining}")
            pending_callback = root.after(1000, tick)

    def start():
        nonlocal remaining, pending_callback
        cancel_pending()
        remaining = 5
        status.set(f"Seconds remaining: {remaining}")
        pending_callback = root.after(1000, tick)

    def cancel():
        cancel_pending()
        status.set("Countdown cancelled. Start to try again.")

    def close():
        cancel_pending()
        root.destroy()

    ttk.Label(frame, textvariable=status).grid(row=0, column=0, columnspan=2, pady=10)
    ttk.Button(frame, text="Start / restart", command=start).grid(row=1, column=0, padx=5)
    ttk.Button(frame, text="Cancel", command=cancel).grid(row=1, column=1, padx=5)
    root.protocol("WM_DELETE_WINDOW", close)
    # after(1000, ...) schedules work no earlier than about one second later.
    # Avoid sleep() or a countdown while-loop in a GUI callback: both block events.
    root.mainloop()


if __name__ == "__main__":
    main()

# DESK CHECK
# Start shows 5, then 4, 3, 2, 1, and Time is up! at roughly one-second intervals.
# Cancel stops updates. Restart resets to 5 without creating two active countdowns.
#
# TRY IT: Restart rapidly, cancel twice, and close the window during a countdown.
# DISCUSS: Why do these nested functions need nonlocal when reassigning shared state?
