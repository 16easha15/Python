from bottle import *
from sqlite3 import *

def db_setup():
	con = None
	try:
		con=connect("ss.db")
		sql = "create table if not exists student(name text,company text,ctc real)"
		cursor = con.cursor()
		cursor.execute(sql)
		con.commit()
	except Exception as e:
		con.rollback()
		print("issue ",e)
	finally:
		if con is not None:
			con.close()
db_setup()

application = Bottle()

@application.route("/",method=["POST","GET"])
def home():
	if request.method == "POST":
		name= request.forms.get("name")
		company= request.forms.get("company")
		ctc=float(request.forms.get("ctc"))
		con= None
		try:
			con=connect("ss.db")
			sql="insert into student values(?,?,?)"
			cursor =con.cursor()
			cursor.execute(sql,(name,company,ctc))
			con.commit()
			msg="congrats"
			return template("home",msg=msg)
		except Exception as e:
			con.rollback()
			print("issue ",e)
		finally:
			if con is not None:
				con.close()
	else:
		return template("home",msg="")
run(application,host="localhost",port=5506,debug=True,reloader=True)
		