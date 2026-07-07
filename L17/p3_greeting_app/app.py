from bottle import *
from datetime import *

application = Bottle()
@application.route("/")
def home():
	dt = datetime.now()
	hr = dt.hour
	if hr < 12:
		msg = str(hr) + " hrs Good Morning "
	elif hr < 16:
		msg = str(hr) + " hrs Good Afternoon"
	else: 
		msg = str(hr) + "hrs Good Evening"
	return template("home",message=msg)
run(application,host="localhost",port=7777,debug=True,reloader=True)