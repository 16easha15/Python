from bottle import *
from sqlite3 import*
DB_NAME="tasks.db"

def db_setup():
	con=None
	try:
		con=connect(DB_NAME)
		sql="create table if not exists tasks(id integer primary key autoincrement ,task text)"
		cursor = con.cursor()
		cursor.execute(sql)
		con.commit()
		print("done")
	except Exception as e:
		con.rollback()
		print("issue",e)
	finally: 
		if con is not None:
			con.close()
db_setup()
application = Bottle()
@application.route("/",method=["POST","GET"])
def home():
	if request.method =="POST":
		task=request.forms.get("task")
		con=None
		try:
			con=connect(DB_NAME)
			sql="insert into tasks(task) values(?)"
			cursor = con.cursor()
			cursor.execute(sql,(task,))
			con.commit()
			print("Data Inserted")
		except Exception as e:
			con.rollback()
			print("issue",e)
		finally: 
			if con is not None:
				con.close()
	con=None
	try:
		con=connect(DB_NAME)
		sql="select id,task from tasks"
		cursor = con.cursor()
		cursor.execute(sql)
		data=cursor.fetchall()
		return template("home",msg=data)
	except Exception as e:
		con.rollback()
		print("issue",e)
	finally: 
		if con is not None:
			con.close()
@application.route("/delete/<i:int>",method=["POST","GET"])
def delete(i):
	con=None
	try:
		con=connect(DB_NAME)
		sql="delete from tasks where id=?"
		cursor = con.cursor()
		cursor.execute(sql,(i,))
		con.commit()
	except Exception as e:
		con.rollback()
		print("issue",e)
	finally: 
		if con is not None:
			con.close()
	redirect("/")
run(application,host="localhost",port=4055,debug=True,reloader=True)


