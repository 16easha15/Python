#BFS - Breadth First Search

#Node A
#A B D E F C 

#Node D
#D E F C B
 
#Node E
#E F C D B

#Node F
#F C D B E

#Node C
#C D B E F 

#Node R 
#R D B E F C  

#Node B
#B  

class Graph:
	def __init__(self):
		self.info = {}
	
	def add(self,start,end):
		if start in self.info:
			self.info[start].append(end)
		else:
			self.info[start] = [end]
	
	def show(self):
		for i in self.info:
			print("NODE",i)
			for j in self.info[i]:
				print(i,"-",j)
	def bfs(self,node):
		visited = [node]
		queue = [node]
		while len(queue)>0:
			s = queue.pop(0)
			print(s,end=" ")
			if s in self.info:
				for n in self.info[s]:
					if n not in visited:
						visited.append(n)
						queue.append(n)
g = Graph()
while True:
	op = int(input("1.add ,2.show,3 BFS and 4 exit "))
	if op == 1:
		start = input("enter start node")
		end = input("enter end node ")
		g.add(start,end)
	elif op == 2:
		g.show()
	elif op == 3:
		node = input("enter node")
		g.bfs(node)
		print()
	elif op == 4:
		break	
	else:
		print("Invalid option")