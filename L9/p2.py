#wapp to perform ans =a/b
#where a and b are integers

print("welcome")
try:
	a = int(input("enter a "))
	b = int(input("enter b "))
	if b == 0:
		print("b should be not zero")
	else:
		ans = a/b
		print("ans = ",ans)
except ValueError:
	print("enter integers only")
print("bye")
