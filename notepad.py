import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog

root = ctk.CTk()

def clr():
    text.delete("1.0", tk.END)

def save():
    with open("note.txt", "w") as f:
        txt = text.get("1.0", tk.END)
        f.write(txt)

def op():
    filepath = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if filepath:
        with open(filepath, "r") as f:
            content = f.read()
            text.delete("1.0", tk.END)
            text.insert("1.0", content)

text = ctk.CTkTextbox(root, height=10, width=30)
text.grid(row=2, column=1, columnspan=10)

btnsa = ctk.CTkButton(root, text="save", command=save)
btnop = ctk.CTkButton(root, text="open", command=op)
btncl = ctk.CTkButton(root, text="clear", command=clr)

btnsa.grid(row=3, column=1)
btnop.grid(row=3, column=2)
btncl.grid(row=3, column=3)

root.mainloop()
