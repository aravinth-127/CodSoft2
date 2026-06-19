import tkinter as tk
from tkinter import messagebox

# Function to perform calculation
def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operation_var.get()

        if operation == "+":
            result = num1 + num2

        elif operation == "-":
            result = num1 - num2

        elif operation == "*":
            result = num1 * num2

        elif operation == "/":
            if num2 == 0:
                messagebox.showerror(
                    "Error",
                    "Division by zero is not allowed!"
                )
                return
            result = num1 / num2

        else:
            messagebox.showwarning(
                "Warning",
                "Please select an operation!"
            )
            return

        result_label.config(text=f"Result: {result}")

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter valid numbers!"
        )

# Main Window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("500x600")   # Increased height
root.resizable(False, False)

# Title
title = tk.Label(
    root,
    text="SIMPLE CALCULATOR",
    font=("Arial", 22, "bold")
)
title.pack(pady=20)

# First Number
tk.Label(
    root,
    text="Enter First Number:",
    font=("Arial", 14)
).pack()

entry1 = tk.Entry(root, width=25, font=("Arial", 14))
entry1.pack(pady=10)

# Second Number
tk.Label(
    root,
    text="Enter Second Number:",
    font=("Arial", 14)
).pack()

entry2 = tk.Entry(root, width=25, font=("Arial", 14))
entry2.pack(pady=10)

# Operation Label
tk.Label(
    root,
    text="Select Operation:",
    font=("Arial", 14)
).pack(pady=10)

# Operation Variable
operation_var = tk.StringVar()

# Radio Buttons
tk.Radiobutton(
    root,
    text="Addition (+)",
    variable=operation_var,
    value="+",
    font=("Arial", 12)
).pack()

tk.Radiobutton(
    root,
    text="Subtraction (-)",
    variable=operation_var,
    value="-",
    font=("Arial", 12)
).pack()

tk.Radiobutton(
    root,
    text="Multiplication (*)",
    variable=operation_var,
    value="*",
    font=("Arial", 12)
).pack()

tk.Radiobutton(
    root,
    text="Division (/)",
    variable=operation_var,
    value="/",
    font=("Arial", 12)
).pack()

# Calculate Button
calculate_btn = tk.Button(
    root,
    text="Calculate",
    font=("Arial", 14, "bold"),
    command=calculate
)
calculate_btn.pack(pady=20)

# Result Label
result_label = tk.Label(
    root,
    text="Result: ",
    font=("Arial", 16, "bold")
)
result_label.pack(pady=20)

# Run Application
root.mainloop()