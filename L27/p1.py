#wamdoopp for DS : Graph = (V,E)

class Graph:
	def __init__(self):
		self.info = {
			
		}
	def add(self,start,end):
		if start in self.info:
			self.info[start].append(end)
		else:
			self.info[start] = [end]
	
	def show(self):
		for i in self.info:
			print("Node ",i)
			for j in self.info[i]:
				print(i,"-",j)
		
g = Graph()
while True:
	op = int(input("1.create ,2. show and 3. exit "))
	if op == 1:
		start = input("enter start ")
		end = input("enter end ")
		g.add(start,end)
	elif op == 2:
		g.show()
	elif op == 3:
		break
	else:
		print("invalid option")