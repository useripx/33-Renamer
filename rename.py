import os
import tkinter as tk
from tkinter import filedialog, messagebox

def rename_extension(directory, old_ext, new_ext):
    if not old_ext.startswith('.'):
        old_ext = '.' + old_ext
    if not new_ext.startswith('.'):
        new_ext = '.' + new_ext

    for filename in os.listdir(directory):
        if filename.endswith(old_ext):
            base = os.path.splitext(filename)[0]
            new_name = base + new_ext
            old_file = os.path.join(directory, filename)
            new_file = os.path.join(directory, new_name)
            os.rename(old_file, new_file)

def browse_directory():
    directory = filedialog.askdirectory()
    if directory:
        entry_directory.delete(0, tk.END)
        entry_directory.insert(0, directory)

def rename_files():
    directory = entry_directory.get()
    old_ext = entry_old_ext.get()
    new_ext = entry_new_ext.get()

    if not directory or not old_ext or not new_ext:
        messagebox.showwarning("Input Error", "Please fill in all fields.")
        return

    try:
        rename_extension(directory, old_ext, new_ext)
        messagebox.showinfo("Success", "Files have been renamed successfully.")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI setup
root = tk.Tk()
root.title("Rename File Extensions")

frame = tk.Frame(root, padx=10, pady=10)
frame.pack(padx=10, pady=10)

label_directory = tk.Label(frame, text="Directory:")
label_directory.grid(row=0, column=0, sticky=tk.W)
entry_directory = tk.Entry(frame, width=40)
entry_directory.grid(row=0, column=1, padx=5)
button_browse = tk.Button(frame, text="Browse", command=browse_directory)
button_browse.grid(row=0, column=2)

label_old_ext = tk.Label(frame, text="Old Extension:")
label_old_ext.grid(row=1, column=0, sticky=tk.W)
entry_old_ext = tk.Entry(frame, width=10)
entry_old_ext.grid(row=1, column=1, sticky=tk.W, padx=5)

label_new_ext = tk.Label(frame, text="New Extension:")
label_new_ext.grid(row=2, column=0, sticky=tk.W)
entry_new_ext = tk.Entry(frame, width=10)
entry_new_ext.grid(row=2, column=1, sticky=tk.W, padx=5)

button_rename = tk.Button(frame, text="Rename", command=rename_files)
button_rename.grid(row=3, columnspan=3, pady=10)

root.mainloop()
