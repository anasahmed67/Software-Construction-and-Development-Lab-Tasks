import tkinter as tk
from tkinter import ttk

# -----------------------------
# MAIN APPLICATION CLASS
# -----------------------------
class ThemedApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Modern Themed Tkinter Interface")
        self.root.geometry("600x450")
        self.root.resizable(False, False)

        # -----------------------------
        # APPLY BUILT-IN THEME
        # -----------------------------
        self.style = ttk.Style()

        # You can change theme to: 'clam', 'alt', 'default', 'classic'
        self.style.theme_use("clam")

        # -----------------------------
        # COLOR SCHEME
        # -----------------------------
        self.bg_color = "#f5f7fa"       # light background
        self.primary_color = "#2c3e50"  # dark blue
        self.accent_color = "#3498db"   # blue
        self.success_color = "#27ae60"  # green
        self.danger_color = "#e74c3c"   # red

        self.root.configure(bg=self.bg_color)

        # -----------------------------
        # FONTS
        # -----------------------------
        self.heading_font = ("Segoe UI", 18, "bold")
        self.label_font = ("Segoe UI", 11)
        self.entry_font = ("Segoe UI", 11)
        self.button_font = ("Segoe UI", 10, "bold")

        # -----------------------------
        # CUSTOM STYLES
        # -----------------------------

        # Heading Label Style
        self.style.configure("Heading.TLabel",
                             font=self.heading_font,
                             foreground=self.primary_color,
                             background=self.bg_color)

        # Normal Label Style
        self.style.configure("Custom.TLabel",
                             font=self.label_font,
                             background=self.bg_color)

        # Entry Style
        self.style.configure("Custom.TEntry",
                             font=self.entry_font,
                             padding=5)

        # Primary Button Style
        self.style.configure("Primary.TButton",
                             font=self.button_font,
                             padding=6,
                             background=self.accent_color)

        self.style.map("Primary.TButton",
                       background=[("active", "#2980b9")])

        # Success Button Style
        self.style.configure("Success.TButton",
                             font=self.button_font,
                             padding=6)

        self.style.map("Success.TButton",
                       background=[("active", "#1e8449")])

        # Danger Button Style
        self.style.configure("Danger.TButton",
                             font=self.button_font,
                             padding=6)

        self.style.map("Danger.TButton",
                       background=[("active", "#c0392b")])

        # -----------------------------
        # BUILD UI
        # -----------------------------
        self.create_widgets()

    # -----------------------------
    # CREATE UI ELEMENTS
    # -----------------------------
    def create_widgets(self):

        # Main Container Frame
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(pady=30)

        # Heading (Visual Hierarchy)
        heading = ttk.Label(main_frame,
                            text="User Registration Form",
                            style="Heading.TLabel")
        heading.grid(row=0, column=0, columnspan=2, pady=20)

        # Name
        ttk.Label(main_frame,
                  text="Full Name:",
                  style="Custom.TLabel").grid(row=1, column=0, sticky="w", pady=10)

        self.name_entry = ttk.Entry(main_frame,
                                    width=30,
                                    style="Custom.TEntry")
        self.name_entry.grid(row=1, column=1, pady=10)

        # Email
        ttk.Label(main_frame,
                  text="Email Address:",
                  style="Custom.TLabel").grid(row=2, column=0, sticky="w", pady=10)

        self.email_entry = ttk.Entry(main_frame,
                                     width=30,
                                     style="Custom.TEntry")
        self.email_entry.grid(row=2, column=1, pady=10)

        # Password
        ttk.Label(main_frame,
                  text="Password:",
                  style="Custom.TLabel").grid(row=3, column=0, sticky="w", pady=10)

        self.password_entry = ttk.Entry(main_frame,
                                        width=30,
                                        show="*",
                                        style="Custom.TEntry")
        self.password_entry.grid(row=3, column=1, pady=10)

        # Buttons Frame
        button_frame = tk.Frame(self.root, bg=self.bg_color)
        button_frame.pack(pady=20)

        # Register Button
        ttk.Button(button_frame,
                   text="Register",
                   style="Primary.TButton",
                   command=self.register).grid(row=0, column=0, padx=10)

        # Clear Button
        ttk.Button(button_frame,
                   text="Clear",
                   style="Success.TButton",
                   command=self.clear).grid(row=0, column=1, padx=10)

        # Exit Button
        ttk.Button(button_frame,
                   text="Exit",
                   style="Danger.TButton",
                   command=self.root.quit).grid(row=0, column=2, padx=10)

    # -----------------------------
    # BUTTON FUNCTIONS
    # -----------------------------
    def register(self):
        print("User Registered")

    def clear(self):
        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)


# -----------------------------
# RUN APPLICATION
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ThemedApp(root)
    root.mainloop()