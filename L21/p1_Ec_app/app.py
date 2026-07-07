from bottle import *
from sqlite3 import *

def db_setup():
	con = None
	try:
		con = connect("reviews.db")
		sql = "create table if not exists reviews(id integer primary key autoincrement, food text, review text)"	
		cursor = con.cursor()	
		cursor.execute(sql)
		con.commit()
		print("db and tb done")	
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
	try:
		con=connect("reviews.db")
		sql = "select food,review from reviews"
		cursor = con.cursor()
		cursor.execute(sql)
		data = cursor.fetchall()
		return template("home",msg=data)
	except Exception as e:
		msg = "db issue"+str(e)
		return template("home",msg=msg)
	finally:
		if con is not None:
			con.close()

@application.route("/create",method=["POST","GET"])
def create():
	if request.method =="POST":
		try:
			food=request.forms.get("food")
			review =  request.forms.get("review")
			con = None
			try:
				con=connect("reviews.db")
				sql = "insert into reviews(food,review) values(?,?)"
				cursor = con.cursor()
				cursor.execute(sql,(food,review))
				con.commit()
				msg = "thank u for the review"
				return template("create",msg=msg)
			except Exception as e:
				msg = "db issue "+str(e)
				return template("create",msg=msg)
			finally:
				if con is not None:
					con.close()
		except Exception as e:
			msg="issue"+str(e)
			return template("create",msg=msg)
	else:
		return template("create",msg="")

#run(application,host="localhost",port=4055,debug=True,reloader=True)

			
	
























