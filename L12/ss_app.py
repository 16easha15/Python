from sqlite3 import *

def db_setup():
	con = None
	try:
		con = connect("ss.db")
		sql = "create table if not exists student(name text,company text,ctc float)"
		cursor = con.cursor()
		cursor.execute(sql)
		con.commit()
		print("db & tb done")
	except Exception as e:
		con.rollback()
		print("issue ", e)
	finally:
		if con is not None:
			con.close()
db_setup()
print("welcome to my app")
name = input("Enter your name")
company = input("enter company name")
ctc = float(input("enter ctc"))

con = None
try:

	con = connect("ss.db")
	sql = "insert into student values(?,?,?)"
	cursor = con.cursor()
	cursor.execute(sql,(name, company, ctc))
	con.commit()
	print("congrats")
except Exception as e:
	con.rollback()
	print("issue ",e)
finally:
	if con is not None:
		con.close()
print("thank u")
