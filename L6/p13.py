#wapf to return sum of first "n" +ve integers
# --> iteratively (DIY)

def sum(num):
	s = 0
	for i in range(1,num+1,1):
		s = s+i
	return s

num = int(input("enter integer "))
if num > 0:
	ans = sum(num)
	print(ans)
else:
	print("Invalid Input")
