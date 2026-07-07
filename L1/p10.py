#wapp to read time in seconds and convert to 1) minutes and 2)hours

sec= int(input("Enter time in seconds "))
min=sec/60
hrs=min/60
print("Minutes ",round(min,2))
print("Hours ",round(hrs,2))
print("Minutes ",round(min,2) , "Hours ",round(hrs,2))