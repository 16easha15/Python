#wapp for a simple calculator

print("welcome")
try:
	a = int(input("enter first integer "))
	b = int(input("enter second integer "))
	op = input("enter + or - or * or / ")

	if op == "+":
		res = a+b
		print("res of addition = ",res)
	elif op == "-":
		res = a-b
		print("res of subtraction = ",res)

	elif op == "*":
		res = a*b
		print("res of multiplication = ",res)

	elif op == "/":
		if b == 0:
			print("b should not be 0")
		else:
			res = a/b
			print("res of division = ",res)
	else:
		print("sorry i dont know")
except (ValueError,typeError):
		print("enter integers only ")
print("bye , see u soon")



