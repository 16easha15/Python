#Wapp to find squareroot of number
#POP
def show(num):
	print("num = ",num)
def sqrt(num):
	if num>=0:
		sqrt = num**0.5
		print("Square Root of ",num," is ",round(sqrt,2))

	else:
		print("enter +ve numbers ")
try:
	num = int(input("Enter Number "))
	show(num)
	sqrt(num)
except ValueError:
	print("please enter numbers only")