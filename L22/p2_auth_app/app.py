import hashlib
from bottle import *
from sqlite3 import *
from datetime import *


DB_NAME ="auth.db"

application = Bottle()

def db_setup():
	con = None
	try:
		con = connect(DB_NAME)
		sql = "create table if not exists users(un varchar(30) primary key,pw varchar(6),dt text)"
		cursor = con.cursor()
		cursor.execute(sql)
		con.commit()
		print("done")
	except Exception as e:
		print("issue ",e)
		con.rollback()	
	finally:
		if con is not None:
			con.close()
	
db_setup()

@application.route("/",method=["POST","GET"])
def home():
	un = request.get_cookie("un",secret="easha")
	if un is None:
		redirect("/login")
	else:
		if request.method == "POST":
			response.delete_cookie("un")
			redirect("login")
		else:
			return template("home",msg=un)

@application.route("/signup",method=["POST","GET"])
def signup():
	if request.method == "POST":
		un = request.forms.get("un")
		pw = request.forms.get("pw")
		cpw = request.forms.get("cpw")

		pw = hashlib.sha256(pw.encode()).hexdigest()
		cpw = hashlib.sha256(cpw.encode()).hexdigest()

		if pw == cpw:
			con= None
			try:
				con = connect(DB_NAME)
				sql ="insert into users(un,pw,dt) values(?,?,?)"
				cursor=con.cursor()
				dt = datetime.now()
				cursor.execute(sql,(un,pw,str(dt)))
				con.commit()
				msg ="registration done successfully"
				return template("signup",msg=msg)
			except Exception as e:
				msg = str(un)+"already exists"+str(e)
				return template("signup",msg=msg)
				con.rollback()
			finally:
				if con is not None:
					con.close()
		else:
			msg="password doesnot match"
			return template("signup",msg=msg)
	else:
		return template("signup",msg="")

@application.route("/login",method=["POST","GET"])
def login():
	if request.method == "POST":
		un = request.forms.get("un")
		pw = request.forms.get("pw")

		pw = hashlib.sha256(pw.encode()).hexdigest()
		con = None
		try:
			con = connect(DB_NAME)
			sql ="select * from users where un=? and pw=?"
			cursor = con.cursor()
			cursor.execute(sql,(un,pw))
			data = cursor.fetchone()
			if data:
				response.set_cookie("un",un,secret="easha")
			else:
				msg ="login failed"
				return template("login",msg=msg)
		except Exception as e:
			msg="issue "+str(e)
			return template("login",msg=msg)
			con.rollback()
		finally:
			if con is not None:
				con.close()
		redirect("/")
	else:
		return template("login",msg="")

run(application,host="localhost",port=4055,debug=True,reloader=True)