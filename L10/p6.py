from tkinter import *
from datetime import *

def show():
	name = ent_name.get()
	if name.replace(" ","").isalpha():
		dt = datetime.now()
		hr = dt.hour
		if hr < 12:
			msg = "Good Morning " + name
		elif hr < 16:
			msg = "Good Afternoon " + name
		else:
			msg = "Good Evening " + name
		lab_msg.configure(text=msg)
	else:
		msg ="Invalid name"
		lab_msg.configure(text=msg)



root = Tk()
root.title("Name app by Easha")
root.geometry("800x400+300+100")
root.resizable(False,False)
f = ("Courier",30,"bold")

lab_name = Label(root,text="Enter Name",font=f)
lab_name.pack(pady=10)
ent_name = Entry(root,font=f)
ent_name.pack(pady=10)
btn_submit = Button(root,text="Submit",font=f,command=show)
btn_submit.pack(pady=10)
lab_msg = Label(root,font=f,fg="Purple")
lab_msg.pack(pady=10)
root.mainloop()
