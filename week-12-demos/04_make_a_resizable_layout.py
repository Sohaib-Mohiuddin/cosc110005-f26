"""Demo 4: Let widgets grow with their window."""

# PROBLEM
# Create a resizable scratchpad for study notes. Notes are not saved to a file.
#
# INPUTS: Typed notes and window resizing.
# OUTPUTS: An expanding text area and a Clear action.
#
# PLAN (PSEUDOCODE)
# 1. Give the root and frame expandable rows and columns.
# 2. Make the text widget stick to all four sides.
# 3. Allow notes to be cleared.

import tkinter as tk
from tkinter import ttk


def main():
    root = tk.Tk()
    root.title('Let widgets grow with their window')
    frame = ttk.Frame(root, padding=20)
    frame.grid(row=0, column=0, sticky="nsew")
    root.geometry("500x300")
    root.minsize(300, 200)
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(1, weight=1)
    ttk.Label(frame, text="Study notes (for this session only):").grid(
        row=0, column=0, sticky="w")
    notes = tk.Text(frame, wrap="word", width=30, height=6)
    notes.grid(row=1, column=0, sticky="nsew", pady=8)
    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=notes.yview)
    scrollbar.grid(row=1, column=1, sticky="ns")
    notes.configure(yscrollcommand=scrollbar.set)

    def clear_notes():
        notes.delete("1.0", tk.END)
        notes.focus_set()

    ttk.Button(frame, text="Clear notes", command=clear_notes).grid(row=2, column=0, sticky="e")
    notes.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()

# DESK CHECK
# The text area expands when the window grows. Clear notes empties it. Long text can scroll.
#
# TRY IT: Resize in both directions, then enter enough lines to need scrolling.
# DISCUSS: Why do both the root and inner frame need layout weights?
