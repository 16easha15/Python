#wapp to find factorial of given integer
#1!=1 2!=2 3!=6 4!=24 5!=120

n= int(input("Enter integer "))
if n>=0:
   i=1
   fact=1
   while i<=n:
       fact=fact*i
       i=i+1
   print("Factorial of",n,"is",fact)
else:
   print("Invalid Input ")