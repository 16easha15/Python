#wamdoopp for Linear DS:Stack ->LIFO
#FILO -> First In Last Out

class Stack:
	def __init__(self):
		self.data = []
	def push(self,ele):
		self.data.append(ele)
		print(ele,"is pushed on stack")
	def pop(self):
		if len(self.data)==0:
			return "stack is empty"
		else:
			return self.data.pop()
	def show(self):
		print(self.data)
s = Stack()
print("Hi")
while True:
	op = int(input("1.push ,2.pop, 3.show and 4 exit "))
	if op == 1:
		ele = int(input("enter Integer "))
		s.push(ele)
	elif op == 2:
		print(s.pop())
	elif op == 3:
		s.show()
	elif op == 4:
		print("Bye")
		break
	else:
		print("Invalid option")