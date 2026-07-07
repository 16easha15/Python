# DRY --> Dont Repeat Yourself

def fact(num):
	f=1
	for i in range(1,num+1,1):
		f = f * i
	return f

n = int(input("enter n "))
r = int(input("enter r "))

ans = fact(n)/(fact(r)*fact(n-r))
print(ans)