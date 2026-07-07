#try to reduce lines of code(loc) of P8

r = int(input("enter rating between 1 to 5 "))

match r:
	case 5 | 4 :
	     print("Excellent")
	case 3 | 2 :
	     print("ok")
	case 1 :
	     print("Poor")
	case _ :
	     print("Invalid Rating")
