print("Starting App")
from bottle import *

application = Bottle()

@application.route("/", method=["POST", "GET"])
def home():
    if request.method == "POST":
        try:
            num = int(request.forms.get("num"))

            if num % 2 == 0:
                msg = str(num) + " is even"
            else:
                msg = str(num) + " is odd"

            return template("home", msg=msg)

        except ValueError:
            msg = "Please enter integers only"
            return template("home", msg=msg)

    else:
        return template("home", msg="")

run(application, host="localhost", port=7777,
    debug=True, reloader=True)