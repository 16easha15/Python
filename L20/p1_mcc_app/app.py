from bottle import *
import requests

application = Bottle()

@application.route("/",method=["POST","GET"])
def home():
	if request.method == "POST":
		try:
			amt = float(request.forms.get("amt"))
			src = request.forms.get("src")
			dest = request.forms.get("dest")
			url = "https://api.exchangerate-api.com/v4/latest/"+src
			res = requests.get(url)
			data = res.json()
			RATE = data["rates"][dest]
			ans = amt * RATE
			msg = str(amt)+" "+src+"="+str(round(ans,2))+" "+dest
			return template("home",msg=msg)
		except ValueError:
			msg = "Invalid amt"
			return template("home",msg="")
		except Exception as e:
			msg ="issue "+str(e)
			return template("home",msg=msg)
	else:
		return template("home",msg="")
run(application,host="localhost",port=4051,debug=True,reloader=True)