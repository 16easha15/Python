from maskpass import askpass
username = input("Enter username ") 
password = askpass("Enter password ",mask="$")

if (username =="kamal") and (password=="classes"):
	print("success")
else:
	print("failure")