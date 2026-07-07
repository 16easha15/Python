#wap to find number is even or odd
#pop--> Procedure oriented programming

def show(num):
	print(num)
def check(num):
	if num % 2 == 0:
		print("even")
	else:
		print("odd")
num = int(input("Enter Integer "))
show(num)
check(num)