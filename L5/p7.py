from getpass import getpass
username = input("Enter username ") 
password = getpass("Enter password ")

if (username =="kamal") and (password=="classes"):
	print("success")
else:
	print("failure")