"""Test a campus event ticket calculator through its interface."""

# PROBLEM
# Calculate the cost of a group of tickets for a campus event.
#
# INPUTS
# A whole-number ticket quantity from 1 to 6 and a ticket type.
#
# OUTPUTS
# A total price or a message explaining how to correct the quantity.
#
# PLAN (PSEUDOCODE)
# 1. Start with an empty quantity and Student tickets selected.
# 2. When Calculate runs, read and validate the quantity.
# 3. Multiply the quantity by the selected price and display the total.
# 4. When Reset runs, restore the starting values and focus the quantity field.

import tkinter as tk
from tkinter import ttk


MIN_TICKETS = 1
MAX_TICKETS = 6
TICKET_PRICES = {"Student": 5, "General": 8}
DEFAULT_TICKET_TYPE = "Student"
START_MESSAGE = "Enter a quantity to see the total."


def build_interface(root):
    root.title("Campus Event Tickets")
    root.columnconfigure(0, weight=1)
    form = ttk.Frame(root, padding=20)
    form.grid(row=0, column=0, sticky="ew")
    form.columnconfigure(0, weight=1)

    quantity = tk.StringVar(root)
    ticket_type = tk.StringVar(root, value=DEFAULT_TICKET_TYPE)
    result = tk.StringVar(root, value=START_MESSAGE)

    def calculate_total():
        try:
            count = int(quantity.get().strip())
        except ValueError:
            result.set("Enter a whole number.")
            quantity_entry.focus_set()
            return

        if not MIN_TICKETS <= count <= MAX_TICKETS:
            result.set(f"Enter a quantity from {MIN_TICKETS} to {MAX_TICKETS}.")
            quantity_entry.focus_set()
            return

        price = TICKET_PRICES[ticket_type.get()]
        result.set(f"Total: ${count * price:.2f}")
        print()

    def reset():
        quantity.set("")
        ticket_type.set(DEFAULT_TICKET_TYPE)
        result.set(START_MESSAGE)
        quantity_entry.focus_set()

    ttk.Label(form, text=f"Ticket quantity ({MIN_TICKETS} to {MAX_TICKETS})").grid(
        row=0, column=0, sticky="w"
    )
    quantity_entry = ttk.Entry(form, textvariable=quantity, width=12)
    quantity_entry.grid(row=1, column=0, sticky="w", pady=(4, 12))
    quantity_entry.bind("<Return>", lambda event: calculate_total())

    choices = ttk.LabelFrame(form, text="Ticket type", padding=8)
    choices.grid(row=2, column=0, sticky="ew", pady=(0, 12))
    for column, (kind, price) in enumerate(TICKET_PRICES.items()):
        option = ttk.Radiobutton(
            choices, text=f"{kind} (${price:.2f})", variable=ticket_type, value=kind
        )
        option.grid(row=0, column=column, sticky="w", padx=(0, 12))

    actions = ttk.Frame(form)
    actions.grid(row=3, column=0, sticky="w")
    ttk.Button(actions, text="Calculate", command=calculate_total).grid(
        row=0, column=0, padx=(0, 8)
    )
    ttk.Button(actions, text="Reset", command=reset).grid(row=0, column=1)

    ttk.Separator(form).grid(row=4, column=0, sticky="ew", pady=12)
    ttk.Label(form, textvariable=result).grid(row=5, column=0, sticky="w")

    quantity_entry.focus_set()
    root.update_idletasks()
    root.minsize(root.winfo_reqwidth(), root.winfo_reqheight())


def main():
    root = tk.Tk()
    build_interface(root)
    root.mainloop()


if __name__ == "__main__":
    main()

# DESK CHECK
# Enter 3 and calculate with Student selected to see Total: $15.00.
# Replace 3 with 7 to see Enter a quantity from 1 to 6.
#
# TRY IT
# Run the cases in 07_ticket_calculator_test_plan.md.
#
# DISCUSS
# Why do we test both 6 and 7 to check the upper limit?
