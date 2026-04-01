import customtkinter as ctk
import tkinter as tk
root=ctk.CTk()
def clr():
    text.delete("1.0",tk.END)
def save():
    with open("note.txt","w") as f:
        txt=text.get("1.0",tk.END)
        f.write(txt)
def open():
    with open()
    
text=ctk.CTkTextbox(root,height=10,width=30)
text.grid(row=2,column=1,columnspan=10)
btnsa=ctk.CTkButton(root,text="save",command=save())
btnop=ctk.CTkButton(root,text="open",command=op())
btncl=ctk.CTkButton(root,text="clear",command=clr())
root.mainloop()