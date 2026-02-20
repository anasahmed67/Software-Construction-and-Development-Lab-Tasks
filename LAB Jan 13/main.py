# Task: Simple Interactive Tkinter GUI Application
# This task demonstrates GUI, Tkinter widgets, and event handling.

import tkinter as tk
from tkinter import messagebox

# 1. Initialize main window
root = tk.Tk()
root.title("Simple Tkinter GUI App")
root.geometry("450x300")  # width x height

# 2. Label widget
label = tk.Label(root, text="Welcome! Enter your name:", font=("Arial", 14))
label.pack(pady=10)

# 3. Entry widget (input field)
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

# 4. Function to greet user
def greet():
    name = entry.get()
    if name:
        label.config(text=f"Hello, {name}! 👋")
        messagebox.showinfo("Greeting", f"Hello, {name}! Nice to meet you.")
    else:
        label.config(text="Please enter your name first.")
        messagebox.showwarning("Warning", "You must type your name!")

# 5. Button widget
greet_button = tk.Button(root, text="Greet Me", font=("Arial", 12), command=greet)
greet_button.pack(pady=10)

# 6. Another Button to clear input
def clear_input():
    entry.delete(0, tk.END)
    label.config(text="Welcome! Enter your name:")

clear_button = tk.Button(root, text="Clear", font=("Arial", 12), command=clear_input)
clear_button.pack(pady=5)

# 7. Exit button
exit_button = tk.Button(root, text="Exit", font=("Arial", 12), command=root.destroy)
exit_button.pack(pady=5)

# 8. Run the GUI event loop
root.mainloop()