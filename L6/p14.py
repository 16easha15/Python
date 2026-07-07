#wapf to return sum of first "n" +ve integers
# --> recursively

def sum(num):
	if num==0:
		return 0
	else:
		return num + sum(num-1)
num = int(input("enter +ve integer "))
if num > 0:
	ans=sum(num)
	print(ans)
else: 
	print("invalid input")






