#linear search 13

def linear_search(data,x):
	for i in range(len(data)):
		if data[i] == x:
			return i
	return -1
data = []
while True:
	op = int(input("1. create, 2. show,3 search and 4. exit "))
	if op == 1:
		ele =int(input("enter element "))
		data.append(ele)
	elif op ==2 :
		print(data)
	elif op == 3:
		x = int(input("enter element to search "))
		pos = linear_search(data,x)
		if pos == -1:
			print(x,"not found ")
		else:
			print(x,"found at index pos ",pos)
	elif op == 4:
		break
	else:
		print("sorry i dont understand ")	