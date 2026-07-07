#matchcase -->python3.10

r = int(input("enter rating between 1 to 5 "))

match r:
	case 5:
	     print("Excellent")
	case 4:
	     print("Excellent")
	case 3:
	     print("ok")
	case 2:
	     print("ok")
	case 1:
	     print("Poor")
	case _:
	     print("Invalid Rating")
