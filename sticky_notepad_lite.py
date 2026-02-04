"""Sticky Notepad Lite - Clean white notepad with save/open"""
import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.title("📌 Sticky Note")
root.geometry("320x280")
root.attributes("-topmost", True)
root.configure(bg="#ffffff")

current_file = [None]
is_sticky = [True]

def toggle():
    is_sticky[0] = not is_sticky[0]
    root.attributes("-topmost", is_sticky[0])
    pin_btn.config(text="📌" if is_sticky[0] else "📍", bg="#4a9f4a" if is_sticky[0] else "#aaa")

def save():
    path = current_file[0] or filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text", "*.txt")])
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text.get("1.0", tk.END))
        current_file[0] = path

def open_file():
    path = filedialog.askopenfilename(filetypes=[("Text", "*.txt"), ("All", "*.*")])
    if path:
        with open(path, "r", encoding="utf-8") as f:
            text.delete("1.0", tk.END)
            text.insert("1.0", f.read())
        current_file[0] = path

# Top bar
bar = tk.Frame(root, bg="#f5f5f5")
bar.pack(fill=tk.X)

pin_btn = tk.Button(bar, text="📌", command=toggle, bg="#4a9f4a", fg="white", relief=tk.FLAT, font=("Segoe UI", 9), cursor="hand2")
pin_btn.pack(side=tk.LEFT, padx=3, pady=3)

tk.Button(bar, text="💾", command=save, bg="#e0e0e0", relief=tk.FLAT, font=("Segoe UI", 9), cursor="hand2").pack(side=tk.LEFT, padx=2)
tk.Button(bar, text="📂", command=open_file, bg="#e0e0e0", relief=tk.FLAT, font=("Segoe UI", 9), cursor="hand2").pack(side=tk.LEFT, padx=2)

# Text area
text = tk.Text(root, wrap=tk.WORD, bg="#ffffff", fg="#333", font=("Segoe UI", 11),
               relief=tk.FLAT, insertbackground="#333", padx=10, pady=8)
text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
text.focus()

# Shortcuts
root.bind("<Control-s>", lambda e: save())
root.bind("<Control-o>", lambda e: open_file())

root.mainloop()
