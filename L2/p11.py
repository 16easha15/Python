#same qts even/odd but using match case

num = int(input("Enter integer "))
match num % 2:
	case 0:
		print("Even")
	case 1:
		print("odd")