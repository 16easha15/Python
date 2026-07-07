from tkinter import *
import requests

root = Tk()
root.title("Live CC App by Kamal Sir")
root.geometry("600x500+300+30")
f = ("Arial" ,30,"bold")

def convert():
	try:
		aid = float(ent_amt.get())
	except ValueError:
		msg = "Invalid amt"
		lab_msg.configure(text=msg,fg="red")
	
	try: 	
		url = " https://v6.exchangerate-api.com/v6/4f11c39f5837aa8debebf47a/latest/USD"
		res = requests.get(url)
		data = res.json()
		DOLLAR = data["conversion_rates"]["INR"]
		air = aid * DOLLAR
		MSG = "₹ " + str(e)
		lab_msg.configure(text=msg,fg="red")
	except Exception as e:
		msg = "issue "+str(e)
		lab_msg.configure(text=msg,fg="blue") 
lab_header = Label(root,text= "Live CC App",font = f)
lab_amt = Label(root,text="Enter Amt in $",font=f)
ent_amt = Entry(root,font=f)
btn_convert = Button(root,text="Convert to ₹",font=f,command=convert)
lab_msg = Label(root,text="",font=f)
lab_header.pack(pady=10)
lab_amt.pack(pady=10)
ent_amt.pack(pady=10)
btn_convert.pack(pady=10)
lab_msg.pack(pady=10)
root.mainloop()


