#bubble sort

def bubble_sort(data):
	n = len(data)
	for i in range(n):
		for j in range(0,n-i-1):
			if data[j]>data[j+1]:
				data[j],data[j+1] = data[j+1],data[j]
data = []
while True:
	op = int(input("1.enter , 2.show ,3. bubble sort and 4.exit  "))
	if op == 1:
		ele = int(input("Enter element "))
		data.append(ele)
	elif op == 2:
		print(data)
	elif op == 3:
		bubble_sort(data)
	elif op == 4:
		break
	else:
		print("Sorry I dont understand ")
