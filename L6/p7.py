#wapf to return whether integer is even or odd

def check(num):
	if num % 2 == 0:
		return "even"
	else:
	    return "odd"

num = int(input("enter number "))
ans = check(num)
print(ans)
 