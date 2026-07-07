#wapp to read four numbers and print lowest and highest

n1=int(input("Enter 1st Number "))
n2=int(input("Enter 2nd Number "))
n3=int(input("Enter 3rd Number "))
n4=int(input("Enter 4th Number "))
low=min(n1,n2,n3,n4)
high=max(n1,n2,n3,n4)
print("Lowest number is: ",low)
print("Highest number is: ",high)