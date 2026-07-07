#create record
from sqlite3 import *
con = None
try:
	con = connect("tcs.db")
	sql = "insert into emp values(?,?,?)"
	cursor = con.cursor()
	eid = int(input("enter empid "))
	name = input("enter emp name ")
	salary = float(input("enter emp Salary "))
	cursor.execute(sql,(eid,name,salary))
	con.commit()
	print("record created")
except Exception as e :
	con.rollback()
	print("issue ",e)
finally:
	if con is None:
		con.close()