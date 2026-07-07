#wapf to return sum and avg of four numbers
 
def average(n1,n2,n3,n4):
    sum = n1+n2+n3+n4
    avg = sum/4
    return sum,avg

n1 = float(input("Enter first number "))
n2 = float(input("Enter Second number "))
n3 = float(input("Enter third number "))
n4 = float(input("Enter four number "))
sum,avg = average(n1,n2,n3,n4)
print("sum = ",round(sum,2))
print("avg = ",round(avg,2))
