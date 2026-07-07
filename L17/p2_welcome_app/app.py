from bottle import *
application = Bottle()

@application.route("/")
def home():
	return template("home")

run(application,host="localhost",port=4051,debug=True,reloader=True)