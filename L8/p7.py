#wapp  to check if the integer is even or odd

print("welcome to my app")

try:
	num = float(input("enter number "))
	square = num ** 2
	print("square = ",round(square,2))
except ValueError:
	print("please enter numbers only ")
print("thankyou")