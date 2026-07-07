#wapp to read rating between 1 to 5 and print 
#5/4-->Excellent, 3/2-->ok else-->Poor

r = int(input("Enter rating between 1 to 5 "))
if r < 1:
	print("Invalid Rating")
elif r > 5:
	print("Invalid Rating")
elif r == 5:
	print("Excellent")
elif r == 4:
	print("Excellent")
elif r == 3:
	print("ok")
elif r == 2:
	print("ok")
else:
	print("Poor")