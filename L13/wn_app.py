from tkinter import *
from tkinter.messagebox import *
from sqlite3 import *

def db_setup():
	con = None
	try:
		con = connect("wn.db")
		sql = "create table if not exists student(id integer primary key autoincrement,name text,choice text)"
		cursor = con.cursor()
		cursor.execute(sql)
		con.commit()	
		print("db & tb done")
	except Exception as e:
		con.rollback()
		print("issue ",e)
	finally:
		if con is not None:
			con.close()
db_setup()

root = Tk()
root.title("What Next App by Easha Kadganve")
root.geometry("1000x500+300+100")
f = ("Arial",30,"bold")

lab_name = Label(root, text = "Enter Name" ,font=f)
ent_name = Entry(root,font=f)
lab_name.place(x=50 , y=50)
ent_name.place(x=400, y=50)

lab_select = Label(root,text="Select One",font=f)
c = IntVar()
c.set(1)
rb_job = Radiobutton(root,text="Job",font=f,variable=c,value=1)
rb_ms = Radiobutton(root,text="MS",font=f,variable=c,value=2)
rb_mba = Radiobutton(root,text="MBA",font=f,variable=c,value=3)
lab_select.place(x=50, y=150)
rb_job.place(x=400, y=150)
rb_ms.place(x=400, y=200)
rb_mba.place(x=400, y=250)

def save():
	name = ent_name.get()
	
	if name == "":
		showerror("name issue ","name should not be empty")
		ent_name.focus()
		return
	
	if not name.replace(" ","").isalpha():
		showerror("name issue ","name should contain only alphabets")
		ent_name.focus()
		return

	choice = ""
	if c.get() ==1:
		choice = "Job"
	elif c.get() ==2:
		choice = "MS"
	else:
		choice = "MBA"
	
	con = None
	try:
		con = connect("wn.db")
		sql = "insert into student(name,choice) values(?,?)"
		cursor =con.cursor()
		cursor.execute(sql,(name,choice))
		con.commit()
		showinfo("success","record created")
		ent_name.delete(0,END)
		c.set(1)
		ent_name.focus()
	except Exception as e:
		con.rollback()
		showerror("issue ",str(e))
	finally:
		if con is not None:
			con.close()
btn_submit = Button(root,text="Submit",font=f,width=20,command=save)
btn_submit.place(x=400,y=350)
root.mainloop()














	













	