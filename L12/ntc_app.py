from tkinter import *
root = Tk()
root.title("Temperature Converter App")
root.geometry("1000x500+300+100")
f = ("Arial" , 30, "bold")

lab_temp = Label(root, text="Enter Temperature",font=f)
lab_temp.place(x=50,y=50)
ent_temp = Entry(root,font=f)
ent_temp.place(x=500, y=50)
lab_select = Label(root,text="Seclect One",font=f)
lab_select.place(x=50,y=150)

off_img = PhotoImage(file="off.png")
on_img = PhotoImage(file="on.png")
c = IntVar()
c.set(1)
rb_cel2fah = Radiobutton(root,text = "Cel 2 Fah",font = f,variable= c,value=1,image=off_img,selectimage=on_img,indicatoron=False,borderwidth=0,compound="left")
rb_fah2cel = Radiobutton(root,text = " Fah 2 Cel ",font = f,variable= c,value=2,image=off_img,selectimage=on_img,indicatoron=False,borderwidth=0,compound="left")
rb_cel2fah.place(x=500,y=150)
rb_fah2cel.place(x=500,y=220)

def convert():
	try:
		temp=float(ent_temp.get())
		if c.get() == 1:
			fah = (temp*1.9)+32
			msg = str(temp)+ "Cel = "+str(round(fah,2)) + "Fah"
			lab_msg.configure(text=msg,fg="blue")
		else:
			cel = (temp-32)/1.9
			msg = str(temp)+ "Fah = "+str(round(cel,2)) + "Cel"
			lab_msg.configure(text=msg,fg="blue")
	except ValueError:
		msg = "please enter correct temp"
		lab_msg.configure(text=msg,fg="red")

btn_convert = Button(root,text="Convert",font=f,command=convert)
lab_msg = Label(root,font=f)
btn_convert.place(x=500,y=320)
lab_msg.place(x=200,y=420)
root.mainloop()










