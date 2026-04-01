import tkinter as tk
root=tk.Tk()
root.title("to-do list")
entry=tk.Entry(root,width=30)
listbx=tk.Listbox(root,width=30)
def additem():
    task=entry.get()
    listbx.insert(tk.END,task)
    entry.delete(0, tk.END)
    load()
def deleteitem():
    if listbx.curselection():
        listbx.delete(listbx.curselection()[0])
def save():
    with open("todo.txt","w") as f:
        tasks=listbx.get(0,tk.END)
        for task in tasks:
            f.write(task+"\n")
            
def load():
    try:
        with open("todo.txt","r") as f:
            tasks=f.readlines()
            for task in tasks:
                listbx.insert(tk.END,task.strip())
    except FileNotFoundError:
        pass
btnad = tk.Button(root, text="add", command=additem)
btnde=tk.Button(root,text="delete",command=deleteitem)
listbx.delete(0,tk.END)
load()
entry.grid(row=1,column=0)
btnad.grid(row=2,column=0)
listbx.grid(row=3,column=0,columnspan=2)
btnde.grid(row=5,column=0)
root.mainloop()