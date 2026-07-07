from tkinter import *
from tkinter.messagebox import *
from sqlite3 import *

def db_setup():
	con = None
	try:
		con = connect("ss.db")
		sql = "create table if not exists student(name text, company text, ctc float)"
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
root.title("Success Story App by Kamal Sir")
root.geometry("600x600+300+100")
f = ("Arial",30,"bold")

lab_name = Label(root,text="Enter Name",font=f)
ent_name = Entry(root,font=f)
lab_name.pack(pady=10)
ent_name.pack(pady=10)

lab_company = Label(root,text="Enter company",font=f)
ent_company = Entry(root,font=f)
lab_company.pack(pady=10)
ent_company.pack(pady=10)

lab_ctc = Label(root,text="Enter CTC",font=f)
ent_ctc = Entry(root,font=f)
lab_ctc.pack(pady=10)
ent_ctc.pack(pady=10)

def save():
	if(ent_name.get() == ""):
		showerror("name issue","name is empty")
		ent_name.focus()
		return
	if(ent_company.get() == ""):
		showerror("company issue","company is empty")
		ent_company.focus()
		return
	if(ent_ctc.get() == ""):
		showerror("ctc issue","ctc is empty")
		ent_ctc.focus()
		return
	
	con = None
	try:
		con = connect("ss.db")
		sql = "insert into student values(?,?,?)"
		cursor = con.cursor()
		cursor.execute(sql,(ent_name.get(),ent_company.get(),ent_ctc.get()))
		con.commit()
		showinfo("success","congrats")
	except Exception:
		con.rollback()
		showerror("issue",str(e))
	finally:
		if con is not None:
			con.close()
btn_save = Button(root,text="Save",font=f,command=save)
btn_save.pack(pady=10)
root.mainloop()
		



















