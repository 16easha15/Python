from bottle import *
import requests 

application = Bottle() 
@application.route("/",method=["POST","GET"])
def home(): 
	if request.method == "POST": 
		try: 
			url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=INR" 
			res = requests.get(url)
			data = res.json() 
			if request.forms.get("filter"):
				name = request.forms.get("name").strip().lower()
				filtered_data = []
				for coin in data:
                    			if name in coin["name"].lower():
                        			filtered_data.append(coin)				
				return template("home", msg=filtered_data)

			return template("home",msg=data) 
		except Exception as e: 
			return template("home",msg=[]) 
	
	return template("home",msg=[])
 
#run(application,host="localhost",port=4055,debug=True,reloader=True)