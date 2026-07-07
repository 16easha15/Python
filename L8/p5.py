#wapp to read atring and count occureence of each letter
# i/p:	kkammal {'k':2,'a':2, 'm':3,'l':1}

string = input("enter a string  ")
counter = {}
for s in string:
	co = counter.get(s)
	if co == None:
		counter[s]=1

	else:
		counter[s]= co + 1
print(counter)