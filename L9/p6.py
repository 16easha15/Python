#wapp to delete an existing file

import os
filename = input("Enter File Name ")
if os.path.exists(filename):
	try:
		os.remove(filename)
		print("file removed")                   
	except Exception as e:
		print("issue ",e)
else:
	print("File doesnt exist")
