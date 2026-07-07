#wapp to read age and print if person can vote

age = int(input("Enter your age "))
if (age <0)or(age>125):
	print("Invalid age")
elif age>=18:
	print("Yes,You can vote")
else:
	print("nope u can't")
