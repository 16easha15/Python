#wapp to read age and weight of user and check if person can donate blood age should be between 25 and 40 weight should be between 55 and 75

age=int(input("Enter your age: "))
weight=int(input("Enter your weight: "))
if ((age>=25) and (age<=40)) and ((weight>=55) and (weight<=75)):
	print("You can surely donate blood")
else:
	print("Sorry u cant donate blood")