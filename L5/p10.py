#wapp to check if the given string is palindrome
#string reads the same from L to R and R to L
#nitin mom dad 
string=input("enter a string ")
rstring="".join(reversed(string))
if string==rstring:
 print("Yes,it is palindrome")
else:
  print("Nopes,it is not palindrome")