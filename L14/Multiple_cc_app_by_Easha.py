from tkinter import *
from tkinter.messagebox import *
import requests

root = Tk()
root.title("Multiple CC App by Easha ")
root.geometry("1000x600+300+20")
f = ("Cambria",30,"bold")

lab_header = Label(root,text="Multiple CC App",font=f)
lab_amt = Label(root,text="Enter Amount ",font=f)
ent_amt = Entry(root,font=f)

lab_src = Label(root,text="Source",font=f)
src = IntVar()
src.set(1)
rb_src_usd = Radiobutton(root,text="USD",variable=src,value=1,font=f)
rb_src_inr = Radiobutton(root,text="INR",variable=src,value=2,font=f)
rb_src_sgd = Radiobutton(root,text="SGD",variable=src,value=3,font=f)

lab_dest = Label(root,text="Destination",font=f)
dest = IntVar()
dest.set(1)
rb_dest_usd = Radiobutton(root,text="USD",variable=dest,value=1,font=f)
rb_dest_inr = Radiobutton(root,text="INR",variable=dest,value=2,font=f)
rb_dest_sgd = Radiobutton(root,text="SGD",variable=dest,value=3,font=f)

def convert():
	try:
		amt = float(ent_amt.get())
	except ValueError:
		msg = "invalid amt"
		lab_msg.configure(text=msg,fg="red")
		return

	source= ""
	if src.get() == 1:
		source = "USD"
	elif src.get() == 2:
		source = "INR"
	else:
		souce = "SGD"

	destination = ""
	if dest.get() == 1:
		destination = "USD"
	elif dest.get() == 2:
		destination = "INR"
	else:
		destination = "SGD"
	
	try:
		url = "https://api.exchangerate-api.com/v4/latest/" +source
		res = requests.get(url)
		data = res.json()
		RATE =data["rates"][destination]
		ans = amt * RATE
		msg = str(amt)+ " "+source + "="+str(round(ans,2))+" "+destination
		lab_msg.configure(text=msg,fg="blue")
	except Exception as e:
		print("issue ",e )

btn_convert = Button(root,text="Convert",font=f,command=convert)
lab_msg = Label(root,text="",font=f)
lab_header.place(x=300,y=20)
lab_amt.place(x=50,y=120)
ent_amt.place(x=400,y=120)
lab_src.place(x=50,y=220)
rb_src_usd.place(x=400,y=220)
rb_src_inr.place(x=550,y=220)
rb_src_sgd.place(x=700,y=220)
lab_dest.place(x=50,y=320)
rb_dest_usd.place(x=400,y=320)
rb_dest_inr.place(x=550,y=320)
rb_dest_sgd.place(x=700,y=320)
btn_convert.place(x=400,y=420)
lab_msg.place(x=50,y=520)
root.mainloop()

