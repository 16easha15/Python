#wapp  to create an empty file

import os 
filename = input("Enter File Name ")
if os.path.exists(filename):
	print(filename, "already exists ")
else:
	f = None
	try:
		f = open(filename,"w")
		print(filename,"created")
	except FileNotFoundError:
		print("directory does not exists")
	except PermissionError:
		print("check directory permission")
	except Exception as e:
		print("other issue",e)
	finally:
		if f is not None:
			f.close()