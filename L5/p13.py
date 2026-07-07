#wapp to print the following pattern
# *
# *  *
# *  *  *
# *  *  *  *

n= int(input("enter n "))
if n>0:
     for i in range(1,n+1,1):	#start stop pause
           print(i*"* ")
else:
	print("invalid input")
