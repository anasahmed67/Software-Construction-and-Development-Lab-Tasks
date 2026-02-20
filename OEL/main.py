# Library Management System using Tkinter
# Fully functional CRUD application with in-memory storage

import tkinter as tk
from tkinter import ttk, messagebox

# ------------------------------
# Main Application Class
# ------------------------------
class LibraryManagementSystem:

    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("900x550")
        self.root.resizable(False, False)

        # In-memory data storage
        self.library_data = []

        # Selected item ID
        self.selected_item = None

        self.create_widgets()

    # ------------------------------
    # UI Layout
    # ------------------------------
    def create_widgets(self):

        # Main Frame
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)

        # ------------------------------
        # Form Frame
        # ------------------------------
        form_frame = tk.LabelFrame(main_frame, text="Book Information", padx=15, pady=15)
        form_frame.grid(row=0, column=0, sticky="ew")

        # Labels and Entry Fields
        tk.Label(form_frame, text="Book ID:").grid(row=0, column=0, sticky="w", pady=5)
        self.book_id_entry = tk.Entry(form_frame, width=30)
        self.book_id_entry.grid(row=0, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="Book Title:").grid(row=1, column=0, sticky="w", pady=5)
        self.book_title_entry = tk.Entry(form_frame, width=30)
        self.book_title_entry.grid(row=1, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="Author Name:").grid(row=2, column=0, sticky="w", pady=5)
        self.author_entry = tk.Entry(form_frame, width=30)
        self.author_entry.grid(row=2, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="Genre:").grid(row=3, column=0, sticky="w", pady=5)
        self.genre_entry = tk.Entry(form_frame, width=30)
        self.genre_entry.grid(row=3, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="Year of Publication:").grid(row=4, column=0, sticky="w", pady=5)
        self.year_entry = tk.Entry(form_frame, width=30)
        self.year_entry.grid(row=4, column=1, pady=5, padx=10)

        tk.Label(form_frame, text="Availability Status:").grid(row=5, column=0, sticky="w", pady=5)
        self.status_combobox = ttk.Combobox(form_frame, values=["Available", "Issued"], state="readonly", width=28)
        self.status_combobox.grid(row=5, column=1, pady=5, padx=10)
        self.status_combobox.current(0)

        # ------------------------------
        # Button Frame
        # ------------------------------
        button_frame = tk.Frame(main_frame, pady=15)
        button_frame.grid(row=1, column=0, sticky="ew")

        tk.Button(button_frame, text="Add Book", width=15, command=self.add_book).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="Update Book", width=15, command=self.update_book).grid(row=0, column=1, padx=10)
        tk.Button(button_frame, text="Delete Book", width=15, command=self.delete_book).grid(row=0, column=2, padx=10)
        tk.Button(button_frame, text="Clear Fields", width=15, command=self.clear_fields).grid(row=0, column=3, padx=10)

        # ------------------------------
        # Table Frame
        # ------------------------------
        table_frame = tk.LabelFrame(main_frame, text="Library Records", padx=10, pady=10)
        table_frame.grid(row=2, column=0, sticky="nsew")

        columns = ("Book ID", "Title", "Author", "Genre", "Year", "Status")

        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=130, anchor="center")

        self.tree.pack(fill="both", expand=True)

        # Bind selection event
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

    # ------------------------------
    # Validation
    # ------------------------------
    def validate_fields(self):
        if not self.book_id_entry.get().strip():
            messagebox.showerror("Error", "Book ID is required.")
            return False
        if not self.book_title_entry.get().strip():
            messagebox.showerror("Error", "Book Title is required.")
            return False
        if not self.author_entry.get().strip():
            messagebox.showerror("Error", "Author Name is required.")
            return False
        if not self.year_entry.get().strip():
            messagebox.showerror("Error", "Year of Publication is required.")
            return False
        return True

    # ------------------------------
    # Add Book
    # ------------------------------
    def add_book(self):
        if not self.validate_fields():
            return

        book = {
            "Book ID": self.book_id_entry.get(),
            "Title": self.book_title_entry.get(),
            "Author": self.author_entry.get(),
            "Genre": self.genre_entry.get(),
            "Year": self.year_entry.get(),
            "Status": self.status_combobox.get()
        }

        self.library_data.append(book)
        self.refresh_table()
        messagebox.showinfo("Success", "Book added successfully.")
        self.clear_fields()

    # ------------------------------
    # Update Book
    # ------------------------------
    def update_book(self):
        if not self.selected_item:
            messagebox.showerror("Error", "Please select a record to update.")
            return

        if not self.validate_fields():
            return

        index = int(self.selected_item)
        self.library_data[index] = {
            "Book ID": self.book_id_entry.get(),
            "Title": self.book_title_entry.get(),
            "Author": self.author_entry.get(),
            "Genre": self.genre_entry.get(),
            "Year": self.year_entry.get(),
            "Status": self.status_combobox.get()
        }

        self.refresh_table()
        messagebox.showinfo("Success", "Book updated successfully.")
        self.clear_fields()

    # ------------------------------
    # Delete Book
    # ------------------------------
    def delete_book(self):
        if not self.selected_item:
            messagebox.showerror("Error", "Please select a record to delete.")
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this book?")
        if confirm:
            index = int(self.selected_item)
            del self.library_data[index]
            self.refresh_table()
            messagebox.showinfo("Success", "Book deleted successfully.")
            self.clear_fields()

    # ------------------------------
    # Clear Fields
    # ------------------------------
    def clear_fields(self):
        self.book_id_entry.delete(0, tk.END)
        self.book_title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.status_combobox.current(0)
        self.selected_item = None
        self.tree.selection_remove(self.tree.selection())

    # ------------------------------
    # Refresh Table
    # ------------------------------
    def refresh_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for index, book in enumerate(self.library_data):
            self.tree.insert("", "end", iid=index, values=(
                book["Book ID"],
                book["Title"],
                book["Author"],
                book["Genre"],
                book["Year"],
                book["Status"]
            ))

    # ------------------------------
    # Row Selection
    # ------------------------------
    def on_row_select(self, event):
        selected = self.tree.selection()
        if selected:
            self.selected_item = selected[0]
            values = self.tree.item(self.selected_item, "values")

            self.book_id_entry.delete(0, tk.END)
            self.book_id_entry.insert(0, values[0])

            self.book_title_entry.delete(0, tk.END)
            self.book_title_entry.insert(0, values[1])

            self.author_entry.delete(0, tk.END)
            self.author_entry.insert(0, values[2])

            self.genre_entry.delete(0, tk.END)
            self.genre_entry.insert(0, values[3])

            self.year_entry.delete(0, tk.END)
            self.year_entry.insert(0, values[4])

            self.status_combobox.set(values[5])


# ------------------------------
# Run Application
# ------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryManagementSystem(root)
    root.mainloop()