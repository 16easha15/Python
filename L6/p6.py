#wapf to priint if the given integer is even or odd

def check(num):
	if num % 2 == 0:
		print("even")
	else:
	    print("odd")

num = int(input("enter number "))
check(num)