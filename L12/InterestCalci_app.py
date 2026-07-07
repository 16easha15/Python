from tkinter import *
root = Tk()
root.title("Interest Calci App")
root.geometry("1000x500+300+100")
f = ("Arial" , 30, "bold")

#Principal
lab_princi = Label(root, text="Enter Principal",font=f)
lab_princi.place(x=50,y=50)
ent_princi = Entry(root,font=f)
ent_princi.place(x=500, y=50)

#Rate of Interest
lab_Int = Label(root, text="Enter Rate of Int.",font=f)
lab_Int.place(x=50,y=120)
ent_Int = Entry(root,font=f)
ent_Int.place(x=500, y=120)

#Time
lab_time = Label(root, text="Enter Time",font=f)
lab_time.place(x=50,y=190)
ent_time = Entry(root,font=f)
ent_time.place(x=500, y=190)

lab_select = Label(root,text="Select One",font=f)
lab_select.place(x=50,y=260)

off_img = PhotoImage(file="off.png")
on_img = PhotoImage(file="on.png")
c = IntVar()
c.set(1)
si = Radiobutton(root,text = "SI",font = f,variable= c,value=1,image=off_img,selectimage=on_img,indicatoron=False,borderwidth=0,compound="left")
ci = Radiobutton(root,text = " CI",font = f,variable= c,value=2,image=off_img,selectimage=on_img,indicatoron=False,borderwidth=0,compound="left")
lab_select.place(x=50,y=260)
si.place(x=500,y=260)
ci.place(x=620,y=260)

def compute():
	try:
		p=float(ent_princi.get())
	except ValueError:
		msg = "incorrect principal:please enter numbers only"
		lab_msg.configure(text=msg,fg="red")
		ent_princi.focus()
		return
	
	try:
		roi=float(ent_Int.get())
	except ValueError:
		msg = "incorrect RateOfInterest:please enter numbers only"
		lab_msg.configure(text=msg,fg="red")
		ent_Int.focus()
		return

	try:
		t=float(ent_time.get())
	except ValueError:
		msg = "incorrect Time:please enter numbers only"
		lab_msg.configure(text=msg,fg="red")
		ent_time.focus()
		return

	if c.get() == 1:
		si = (p*roi*t)/100
		msg = "SI = "+str(round(si,2))
		lab_msg.configure(text=msg)
	else:
		ci = p *((1+roi /100)**t) - p
		msg = "CI = "+str(round(ci,2))
		lab_msg.configure(text=msg)

btn_compute = Button(root,text="Compute",font=f,command=compute)
lab_msg = Label(root,font=f)
btn_compute.place(x=300,y=340)
lab_msg.place(x=100,y=420)
root.mainloop()










