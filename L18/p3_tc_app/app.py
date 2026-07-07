from bottle import *

application = Bottle()

@application.route("/",["POST","GET"])
def home():
	if request.method == "POST":
		try:
			temp = float(request.forms.get("temp"))
			choice = request.forms.get("choice")
			if choice == "c2f":
				ans = (temp * 1.9)+32
				msg = "Cel = "+str(temp)+"Fah = "+str(round(ans,2))
				return template("home",msg=msg)
			else:
				ans = (temp-32)/1.9
				msg = "Fah = "+str(temp)+"Cel ="+str(round(ans,2))
		except ValueError:
			msg = "temperature should be in numbers only"
			return template("home",msg=msg)
	else:
		return template("home",msg="")
run(application,host="localhost",port=4053,debug=True,reloader=True)
