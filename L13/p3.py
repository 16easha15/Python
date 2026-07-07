#view record
from sqlite3 import *
con = None
try:
	con = connect("tcs.db")
	sql = "select eid,name,salary from emp"
	cursor = con.cursor()
	cursor.execute(sql)
	data = cursor.fetchall()
	for d in data:
		print("eid = ",d[0],"name = ",d[1],"salary = ",d[2])
except Exception as e :
	print("issue ",e)
finally:
	if con is None:
		con.close()