#Recursive function

def fact(num):
	if num == 0:
		return 1
	else:
		return num * fact(num-1)

n = int(input("enter n "))
r = int(input("enter r "))

ans = fact(n)/(fact(r)*fact(n-r))
print(ans)
	