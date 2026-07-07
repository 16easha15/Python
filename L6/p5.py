#wapf to return the min of 3 numbers

def minimum(n1,n2,n3):
    ans = min(n1,n2,n3)
    return ans

n1 = float(input("Enter first number "))
n2 = float(input("Enter Second number "))
n3 = float(input("Enter third number "))
ans = minimum(n1,n2,n3)
print("min = ",round(ans,2))