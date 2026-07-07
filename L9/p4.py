#wapp to create an empty file

import os
filename = input("Enter file Name ")
if os.path.exists(filename):
	print(filename,"already exists")
else:
	f = open(filename,"w")
	print(filename,"created")
	f.close()
