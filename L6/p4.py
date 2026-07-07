#wapf to return avg of three numbers
 
def average(n1,n2,n3):
    sum = n1+n2+n3
    avg = sum/3
    return avg

n1 = float(input("Enter first integer "))
n2 = float(input("Enter Second integer "))
n3 = float(input("Enter third integer "))
avg = average(n1,n2,n3)
print("avg = ",round(avg,2))