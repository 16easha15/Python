#update record
from sqlite3 import *
con = None
try:
	con = connect("tcs.db")
	sql = "update emp set name = ?, salary = ? where eid = ?"
	cursor = con.cursor()
	eid = int(input("enter empid "))
	name = input("enter emp name ")
	salary = float(input("enter emp Salary "))
	cursor.execute(sql,(name,salary,eid))
	con.commit()
	print(cursor.rowcount," record's update")
except Exception as e :
	con.rollback()
	print("issue ",e)
finally:
	if con is None:
		con.close()