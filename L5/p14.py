#wapp to print the following
# $ $ $ $
# $ $ $
# $ $
# $

n= int(input("enter n "))
if n>0:
     for i in range(n,0,-1):	#start stop pause
           print(i*"* ")
else:
	print("invalid input")