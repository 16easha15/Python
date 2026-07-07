#wapp to demo set

#declare
s1=set()
print(s1,type(s1))

#initalize
s2={10,20,30,40,50,20,10}
print(s2,type(s2))

#add
s2.add(50)
s2.add(10)
print(s2)


#remove
s2.remove(10)
print(s2)

#check
print(40 in s2)