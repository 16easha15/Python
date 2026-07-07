#DFS- Depth First Search

#dfs- A
#A B D E F C 
#dfs - D
#D E F C B 
#dfs - E
#E F C D B
#dfs - F
#F C D E B
#dfs - C
#C D E F B
#dfs - R
#R D E F C  B 
#dfs - B
#B

class Graph:
	def __init__(self):
		self.info = {}
	def add(self,start,end):
		if start in self.info:
			self.info[start].append(end)
		else:
			self.info[start]=[end]
	def show(self):
		for i in self.info:
			print("NODE ",i)
			for j in self.info[i]:
				print(i,"-",j)
	visited = []
	def dfs(self,node):
		if node not in Graph.visited:
			print(node,end=" ")
			Graph.visited.append(node)
			if node in self.info:
				for n in self.info[node]:
					self.dfs(n)
g = Graph()
while True:
	op = int(input("1. add, 2. show , 3 DFS and 4 exit "))
	if op == 1:
		start = input("enter start node ")
		end = input("enter end node ")
		g.add(start,end)
	elif op == 2:
		g.show()
	elif op == 3:
		Graph.visited.clear()
		node = input("enter node ")
		g.dfs(node)
		print()
	elif op == 4:
		break
	else:
		print("invalid option")			    








