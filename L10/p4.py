#GUI
from tkinter import *
from datetime import *
root = Tk()
root.title("Greeting App")
root.geometry("800x100+400+300")

dt = datetime.now()
hr = dt.hour

if hr < 12:
	msg = "Good Morning"
elif hr < 16:
	msg = "Good Afternoon"
else:
	msg = "Good Evening"

f =("Times New Roman",40,"bold")
lab = Label(root,text=msg,font=f,fg="Purple")
lab.pack(pady=10)
root.mainloop()