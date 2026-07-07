# gui

from tkinter import *

root = Tk()
root.title("My first App")
root.geometry("800x200+310+250")
f = ("Arial",50,"bold","italic")

lab = Label(root,text="Good Morning",font = f,fg="purple")
lab.pack(pady=50)
root.mainloop()