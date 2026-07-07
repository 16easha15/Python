#wapp to read marks between 0 to 100
#print A-->m>80 ,B-->m>60,c--.m>40else D
m = int(input("Enter marks between 0 to 100"))
if(m<0)or(m>100):
	print("Invalid marks")
elif (m>80):
	print(" Grade A")
elif (m>60):
	print("Grade B")
elif (m>40):
	print("Grade C")
else :
	print("Grade D")