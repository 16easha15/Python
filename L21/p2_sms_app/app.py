from bottle import *
from sqlite3 import *
DB_NAME = "eit.db"

#Database and table creation 
def db_setup():
	con = None
	try:
		con = connect(DB_NAME)
		sql = "create table if not exists student(rno integer primary key,name text , marks int)"
		cursor = con.cursor()
		cursor.execute(sql)
		con.commit()
		print("db and tb done")
	except Exception as e:
		con.rollback()
		print("issue ",e)
	finally:
		if con is not None:
			con.close()
db_setup()

application = Bottle()

#Home Page
@application.route("/",method=["POST","GET"])
def home():
	try:
		con = connect(DB_NAME)
		sql = "select rno,name,marks from student"
		cursor = con.cursor()
		cursor.execute(sql)
		data = cursor.fetchall()
		return template("home",msg=data)
	except Exception as e:
		msg = "db issue "+str(e)
		return template("home",msg=msg)		
	finally:
		if con is not None:
			con.close()

#Create Page ->Insertion of Data
@application.route("/create",method=["POST","GET"])
def create():
	if request.method == "POST":
		try:
			rno = int(request.forms.get("rno"))
			name = request.forms.get("name")
			marks = int(request.forms.get("marks"))
			# Name Validation
			if name == "":
				msg = "Name cannot be empty."
				return template("create",msg=msg)

			elif not name.replace(" ","").isalpha():
				msg = "Name should contain only alphabets."
				return template("create",msg=msg)
			elif len(name.strip()) < 2:
				msg = "Name should contain at least 2 letters."
				return template("create",msg=msg)
			con = None
			try:
				con = connect(DB_NAME)
				sql = "insert into student(rno,name,marks) values(?,?,?)"
				cursor = con.cursor()
				cursor.execute(sql,(rno,name,marks))
				con.commit()
				msg = "Student Saved Successfully"
				return template("create",msg=msg)
			except Exception as e:
				msg = "db issue "+str(e)
				return template("create",msg=msg)	
			finally:
				if con is not None:
					con.close()
		except Exception as e:
				msg = "issue "+str(e)
				return template("create",msg=msg)
	else:
		return template("create",msg="")
		
#Delete Page
@application.route("/delete/<r:int>",method=["POST","GET"])
def delete(r):
	con = None
	try:
		con = connect(DB_NAME)
		sql="delete from student where rno=?"
		cursor = con.cursor()
		cursor.execute(sql,(r,))
		con.commit()
	except Exception as e:
		msg = "issue "+str(e)
		return template("home",msg=msg)
	finally:	
		if con is not None:
			con.close()
	redirect("/")

#Edit Page
@application.route("/edit/<r:int>",method=["POST","GET"])
def edit(r):
	if request.method == "POST":
		try:
			rno = int(request.forms.get("rno"))
			name = request.forms.get("name")
			marks = int(request.forms.get("marks"))
			# Name Validation
			if name == "":
				msg = "Name cannot be empty."
				return template("edit",msg=(rno,name,marks),msg1=msg)
			elif not name.replace(" ","").isalpha():
				msg = "Name should contain only alphabets."
				return template("edit",msg=(rno,name,marks),msg1=msg)
			elif len(name.strip()) < 2:
				msg = "Name should contain at least 2 letters."
				return template("edit",msg=(rno,name,marks),msg1=msg)
			print(rno,name,marks)
			con = None
			try:
				con= connect(DB_NAME)
				sql = "update student set name=?,marks=? where rno=?"
				cursor = con.cursor()
				cursor.execute(sql,(name,marks,rno))
				con.commit()
				msg="Data Updated"
				print(msg)
			except Exception as e:
				print("issue ",e)
			finally:
				if con is not None:
					con.close()
		except Exception as e:
				msg = "issue "+str(e)
				print(msg)
		redirect("/")
	else:
		con = None
		try:
			con = connect(DB_NAME)
			sql = "select rno,name,marks from student where rno=?"
			cursor = con.cursor()
			cursor.execute(sql,(r,))
			data = cursor.fetchone()
			return template("edit",msg=data,msg1="")
		except Exception as e:
			msg = "db issue "+str(e)
			print(msg)
		finally:
			if con is not None:
				con.close()
	
#run(application,host="localhost",port=4055,debug=True,reloader=True)