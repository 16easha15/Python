#delete record
from sqlite3 import *
con = None
try:
	con = connect("tcs.db")
	sql = "delete from emp where eid = ?"
	cursor = con.cursor()
	eid = int(input("enter empid "))
	cursor.execute(sql,(eid, w))
	con.commit()
	print(cursor.rowcount," record deleted")
except Exception as e :
	con.rollback()
	print("issue ",e)
finally:
	if con is None:
		con.close()