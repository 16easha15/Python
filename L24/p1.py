#Wapp to find sqaureroot of number
#sp
try:
	num = int(input("Enter Number "))
	if num >=0:
		sqrt= num**0.5
		print("Square Root of ",num," is ",round(sqrt,2))
	else:
		print("please enter +ve numbers")
except ValueError:
	print("please enter number")
		
	
