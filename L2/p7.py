#try to reduce lines of code(loc) of P6

r = int(input("Enter rating between 1 to 5 "))
if (r < 1)or(r > 5):
	print("Invalid Rating")
elif (r == 5)or(r == 4):
	print("Excellent")
elif (r == 3)or(r == 2):
	print("ok")
else:
	print("Poor")