#wapp to read two strings and check if they are anagrams
#anagrams: strings having same letters but diff meaning
#silent listen 			heart earth
#eilnst eilnst		        aehrt aehrt

s1=input("Enter String1 ")
ss1=input("".join(sorted(s1)))
s2=input("Enter String2 ")
ss2=input("".join(sorted(s2)))
if ss1==ss2:
	print("yes they are anagram")
else:
	print("no they are not anagram")