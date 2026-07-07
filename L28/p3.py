#insertion sort
def insertion_sort(data):
	n = len(data)
	for i in range(n):
		key = data[i]
		j = i-1
		while (j>=0) and (key<data[j]):
			data[j+1] =data[j]
			j = j - 1
		data[j+1]=key
		print(data)
data = []
while True:
	op = int(input("1. create,2. show,3. insertion sort and 4. exit "))
	if op == 1:
		ele = int(input("enter element "))
		data.append(ele)
	elif op == 2:
		print(data)
	elif op == 3:
		insertion_sort(data)
	elif op == 4:
		break
	else:
		print("sorry i dont understand ")
