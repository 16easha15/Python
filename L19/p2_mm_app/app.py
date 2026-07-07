from bottle import *
import requests

application = Bottle()

@application.route("/",method=["POST","GET"])
def home():
	if request.method == "POST":
		try:
			url="https://motivational-spark-api.vercel.app/api/quotes/random"
			res = requests.get(url)
			print(r.status_code)
			print(r.text)
			data = res.json()
			author = data["author"]
			quote = data["quote"]
			return template("home",author=author,quote=quote)
		except Exception as e:
			msg = "issue"+str(e)
			return template("home",author=msg,quote="")
	else:
		return template("home",author="",quote="")

#run(application,host="localhost",port=4501,debug=True,reloader=True)
			
			