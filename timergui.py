import customtkinter as ctk
root=ctk.CTk()
time_left=1500
running = False
label2=ctk.CTkLabel(root,text="25:00")
def display():
    global time_left, running

    if not running:
        return

    minutes = time_left // 60
    seconds = time_left % 60

    label2.configure(text=f"{minutes:02}:{seconds:02}")

    time_left -= 1

    if time_left >= 0:
        root.after(1000, display)
def reset():
    global time_left, running
    running = False
    time_left = 1500
    label2.configure(text="25:00")
def start():
    global running
    if not running:
        running = True
        display()
def stop():
    global running
    running = False
btnstart = ctk.CTkButton(root, text="Start", command=start)
btnstop = ctk.CTkButton(root, text="Stop", command=stop)
btnreset = ctk.CTkButton(root, text="Reset", command=reset)
btnstart.grid(row=1, column=0)
btnstop.grid(row=1, column=1)
btnreset.grid(row=1, column=2)
label2.grid(row=0,column=1)
root.mainloop()