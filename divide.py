import tkinter as tk
from tkinter import filedialog, messagebox
from PyPDF2 import PdfReader, PdfWriter
import os

def split_pdf():
    try:
        input_path = filedialog.askopenfilename(
            title="Select PDF file",
            filetypes=[("PDF Files", "*.pdf")]
        )
        if not input_path:
            return

        # Read user inputs
        try:
            remove_start = int(start_entry.get())
            remove_end = int(end_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers.")
            return

        # Read PDF
        reader = PdfReader(input_path)
        total_pages = len(reader.pages)

        # Calculate range
        start_index = remove_start
        end_index = total_pages - remove_end

        if start_index >= end_index:
            messagebox.showerror("Error", "Too many pages removed. Nothing left.")
            return

        # Output file names
        base_name = os.path.splitext(os.path.basename(input_path))[0]
        odd_path = os.path.join(os.path.dirname(input_path), f"{base_name}_odd.pdf")
        even_path = os.path.join(os.path.dirname(input_path), f"{base_name}_even_reversed.pdf")

        odd_writer = PdfWriter()
        even_writer = PdfWriter()
        even_pages = []

        kept_indices = list(range(start_index, end_index))

        # Reindex pages
        for new_pos, orig_i in enumerate(kept_indices):
            page = reader.pages[orig_i]
            new_page_number = new_pos + 1
            if new_page_number % 2 == 1:
                odd_writer.add_page(page)
            else:
                even_pages.append(page)

        # Add even pages reversed
        for page in reversed(even_pages):
            even_writer.add_page(page)

        # Write output files
        with open(odd_path, "wb") as f:
            odd_writer.write(f)
        with open(even_path, "wb") as f:
            even_writer.write(f)

        messagebox.showinfo(
            "Success",
            f"PDF processed successfully!\n\nOdd: {odd_path}\nEven (reversed): {even_path}"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))


# GUI setup
root = tk.Tk()
root.title("PDF Splitter (Odd / Even Reversed)")
root.geometry("400x250")
root.resizable(False, False)

tk.Label(root, text="Remove pages from START:", font=("Arial", 11)).pack(pady=5)
start_entry = tk.Entry(root, width=10, font=("Arial", 11))
start_entry.pack(pady=2)
start_entry.insert(0, "0")

tk.Label(root, text="Remove pages from END:", font=("Arial", 11)).pack(pady=5)
end_entry = tk.Entry(root, width=10, font=("Arial", 11))
end_entry.pack(pady=2)
end_entry.insert(0, "0")

tk.Button(
    root,
    text="Select PDF and Split",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    relief="raised",
    command=split_pdf
).pack(pady=20)

tk.Label(root, text="© Akshat's PDF Splitter", font=("Arial", 9), fg="gray").pack(side="bottom", pady=5)

root.mainloop()
