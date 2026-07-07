from bottle import *

application = Bottle()

@application.route("/",method=["POST","GET"])
def home():
	if request.method == "POST":
		try:
			num = float(request.forms.get("num"))
			if num >=0:
				ans = num**0.5
				msg = "square root of "+str(num)+" = "+str(round(ans,2))
				return template("home",msg=msg)
			else:
				msg="please enter +ve numbers only"
				return template("home",msg=msg)
		except ValueError:
			msg = "please enter numbers only"
			return template("home",msg=msg)
	else:
		return template("home",msg="")

#run(application,host="localhost",port=4050,debug=True,reloader=True)