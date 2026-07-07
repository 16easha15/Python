#wapp  to perform ans = a/b
#where a and b are integers

print("welcome")
try:
	a = int(input("enter a "))
	b = int(input("enter b "))
	ans = a/b
	print("ans = ",ans)
except ValueError:
	print("enter integers only")
except ZeroDivisionError:
	print("b should be not zero")
print("bye")
