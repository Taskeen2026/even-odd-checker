
import tkinter as tk

# Main Window
root = tk.Tk()
root.title("Even & Odd Checker")
root.geometry("430x450")
root.resizable(False, False)
root.configure(bg="#18181B")

# Colors
PINK = "#F4A6C1"
WHITE = "#FFFFFF"
ZINC = "#27272A"

# Check Function
def check_number():
    user_input = entry.get().strip()

    if not user_input:
        result.config(text="Please enter a number!", fg=PINK)
        return

    try:
        number = int(user_input)

        if number % 2 == 0:
            result.config(
                text=f"{number} is EVEN",
                fg=PINK
            )
            message.config(text="This is an even number.")

        else:
            result.config(
                text=f"{number} is ODD",
                fg=PINK
            )
            message.config(text="This is an odd number.")

    except ValueError:
        result.config(text="Invalid Number!", fg="#FF7777")
        message.config(text="Please enter a whole number.")

# Clear Function
def clear():
    entry.delete(0, tk.END)
    result.config(text="Your result will appear here", fg=WHITE)
    message.config(text="")
    entry.focus()

# Heading
tk.Label(
    root,
    text="WELCOME",
    font=("Arial", 13, "bold"),
    fg=PINK,
    bg="#18181B"
).pack(pady=(30, 10))

tk.Label(
    root,
    text="EVEN OR ODD",
    font=("Arial", 25, "bold"),
    fg=WHITE,
    bg="#18181B"
).pack()

tk.Label(
    root,
    text="NUMBER CHECKER",
    font=("Arial", 15, "bold"),
    fg=PINK,
    bg="#18181B"
).pack(pady=5)

# Input Box
tk.Label(
    root,
    text="Enter Any Whole Number",
    font=("Arial", 11),
    fg=WHITE,
    bg="#18181B"
).pack(pady=(30, 10))

entry = tk.Entry(
    root,
    font=("Arial", 17),
    justify="center",
    bg=ZINC,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
entry.pack(ipady=12, padx=55, fill="x")

# Check Button
tk.Button(
    root,
    text="CHECK NUMBER",
    font=("Arial", 11, "bold"),
    bg=PINK,
    fg="#18181B",
    relief="flat",
    cursor="hand2",
    command=check_number
).pack(fill="x", padx=55, pady=(20, 10), ipady=10)

# Clear Button
tk.Button(
    root,
    text="CLEAR",
    font=("Arial", 11, "bold"),
    bg="#D4D4D8",
    fg="#18181B",
    relief="flat",
    cursor="hand2",
    command=clear
).pack(fill="x", padx=55, ipady=10)

# Result
result = tk.Label(
    root,
    text="Your result will appear here",
    font=("Arial", 16, "bold"),
    fg=WHITE,
    bg="#18181B"
)
result.pack(pady=(25, 5))

message = tk.Label(
    root,
    text="",
    font=("Arial", 10),
    fg=WHITE,
    bg="#18181B"
)
message.pack()

# Enter Key
root.bind("<Return>", lambda event: check_number())

entry.focus()
root.mainloop()
