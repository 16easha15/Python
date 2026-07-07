#wapp  to ask for the name
# and den wish GM/GA/GE

from datetime import *
name = input("Enter Your Name ")
if name.replace(" ","").isalpha():
	dt = datetime.now()
	hr = dt.hour
	if hr < 12:
		msg = "Good Morning " + name
	if hr < 16:
		msg = "Good Afternoon " + name
	else:
		msg = "Good Evening " + name
	print(msg)
else:
	print("invalid name")