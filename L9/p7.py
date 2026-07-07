#wapp  to write into an existing file
#old data gone ,only naya  data

import os
filename = input("Enter File Name ")

if os.path.exists(filename):
	f = None
	try:
		f = open(filename,"w")
		data = input("enter data ")
		f.write(data + "\n")
	except Exception as e:
		print("issue",e)
	finally:
		if f is not None:
			f.close()
else:
	print(filename,"doesnot exists")
