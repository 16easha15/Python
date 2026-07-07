#wapp to check if the given nation is g7

g7 = ("usa","canada","uk","italy","france","japan")
while True:
	op = int(input("1 check and 2 exit "))
	if op == 1:
		nation = input("enter nation name ")
		nation = nation.lower()
		if nation in g7:
			print("yes",nation ,"is g7")
		else: 
			print("no",nation ,"is not g7")
	elif op == 2:
		break
	else:
		print("invalid option")