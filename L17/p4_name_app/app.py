from bottle import *
application = Bottle()

@application.route("/",method=["POST","GET"])
def index():
	if request.method =="POST":
		name = request.forms.get("name")
		if name == "":
			msg = "name cannot be empty"
			return template("index",msg=msg)
		elif not name.replace(" ","").isalpha():
			msg = "name should contain only alphabets"
			return template("index",msg=msg)
		elif len(name)<2:
			msg = "name should min 2 characters"
			return template("index",msg=msg)
		else:
			msg="Welcome "+name.title()
			return template("index",msg=msg)
	else:
		return template("index",msg="")

run(application,host="localhost",port=7777,debug=True,reloader=True)