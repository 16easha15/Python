#database and table 
from sqlite3 import *
con = None
try:
	con = connect("tcs.db")
	sql = "create table if not exists emp(eid integer primary key,name text,salary float)"
	cursor = con.cursor()
	cursor.execute(sql)
	con.commit()
	print("db & tb done")
except Exception as e :
	con.rollback()
	print("issue ",e)
finally:
	if con is None:
		con.close()