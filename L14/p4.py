from tkinter import *
from tkinter.messagebox import *
from tkinter.scrolledtext import *
from pymongo import *

f = ("Cambria",24,"bold")


# function for navigations

def mw_to_pw():
	mw.withdraw()
	pw.deiconify()
def pw_to_mw():
	pw.withdraw()
	mw.deiconify()

def mw_to_sw():
	mw.withdraw()
	sw.deiconify()

def sw_to_mw():
	sw.withdraw()
	mw.deiconify()

# functions for db operations

def save():
	con = None
	try:
		con = MongoClient("localhost",27017)
		db = con["jc18june26"]
		coll = db["reviews"]
		name = pw_st_name.get(0.0,END)
		review = pw_st_review.get(0.0,END)
		doc = {"name":name,"review":review}
		coll.insert_one(doc)
		show_info("success","thank u for the review")
		pw_st_name.delete(0.0,END)
		pw_st_review.delete(0.0,END)
		pw_st_name.focus()
	except Exception as e:
		msg = "issue " +str(e)
		showerror("issue ",msg)
	finally:
		if con is not None:
			con.close()

def review():
	con = None
	try:
		con = MongoClient("localhost",27017)
		db = con["jc18june26"]
		coll = db["reviews"]
		data = coll.find()
		info = ""
		for d in data:
			name = d["name"]
			review = d["review"]
			info = info + "Name = " +str(name) + "\nReview = " + str(review) + "\n-----\n"
		sw_st_data.insert(INSERT,info)
	except Exception as e:
		msg = "issue "+str(e)
		showerror("issue ",msg)
	finally:
		if con is not None:
			con.close()		


#main window
mw = Tk()
mw.title("Main Window")
mw.geometry("600x600+300+30")

mw_btn_post = Button(mw,text="Post Review",font = f,command=mw_to_pw)
mw_btn_show = Button(mw,text="Show Review",font = f,command=mw_to_sw)
mw_btn_post.pack(pady=10)
mw_btn_show.pack(pady=10)

#post window

pw = Toplevel()
pw.title("Post Window")
pw.geometry("600x600+300+30")

pw_lab_name = Label(pw,text="Enter Food Name",font=f)
pw_st_name = ScrolledText(pw,font=f,width=20,height=2)
pw_lab_review = Label(pw,text="Enter Food Review",font=f)
pw_st_review = ScrolledText(pw,font=f,width=20,height=2)
pw_btn_submit = Button(pw,text="Submit",font=f,command=save)
pw_btn_back = Button(pw,text="Back to Main",font=f,command=pw_to_mw)

pw_lab_name.pack(pady=10)
pw_st_name.pack(pady=10)
pw_lab_review.pack(pady=10)
pw_st_review.pack(pady=10)
pw_btn_submit.pack(pady=10)
pw_btn_back.pack(pady=10)

#show window
sw = Toplevel()
sw.title("Post Window")
sw.geometry("600x600+300+30")

sw_st_data = ScrolledText(sw,font=f,width=24,height=12)
sw_btn_back = Button(sw,text="Back to Main",font=f,command=sw_to_mw)
sw_st_data.pack(pady=10)
sw_btn_back.pack(pady=10)

mw.mainloop()
