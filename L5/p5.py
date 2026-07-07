#wapp to ask for the fname and lname and if they are valid then welcome
#fname amit lname sharma 	Welcome Amit Sharma

fname=input("Enter first Name ")
if fname.isalpha():
	lname=input("Enter Last Name ")
	if lname.isalpha():
		msg="Welcome "+fname.title()+" "+lname.title()
		print("msg= ",msg)
	else:
		print("Invalid lastname")
else:
	print("Invalid Firstname")