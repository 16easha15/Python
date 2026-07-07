#wapp to find square of given number


print("welcome to my app")

try:
	num = int(input("enter integer "))
	if num % 2 == 0:
		print("even")
	else:
		print("odd")
except ValueError:
	print("please enter integers only ")
print("bye")