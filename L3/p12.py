#p12 --> make p11--> compact, try to use shorthand operators(+=,-=,*=)
n= int(input("Enter integer "))
if n>=0:
   i,fact=1,1
   while i<=n:
       fact *= i
       i +=1
   print("Factorial of",n,"is",fact)
else:
   print("Invalid Input ")