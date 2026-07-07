#same as p3-->match case

year =int(input("enter year "))
match year % 4:
	case 0:
		print("yes it is leap year")
	case _:
		print("nopes it is not a leap year")