#inorder LVR:20 50 60 100 100 200
#post-order LRV : 20 60 50 100 200 100
#preorder  VLR : 100 50 20 60 200 100


#inorder: LVR : 250 400 450 500 700 900
#preorder: VLR : 500 400 250 450 700 900
#postorder LRV : 250 450 400 900 700 500


#inorder: 20 30 40 50 60 70 80
#preorder : 50 30 20 40 70 60 80
#postorder : 20 40 30 60 80 70 50 

#wamdoopp for Tree :BST - Traversal

class Tree:
	def __init__(self,data):
		self.data = data
		self.left = None
		self.right = None
	def add(self,ele):
		if ele <self.data:
			if self.left == None:
				self.left = Tree(ele)
			else:
				self.left.add(ele)
		else:
			if self.right == None:
				self.right = Tree(ele)
			else:
				self.right.add(ele)
	def show(self):
		if self.left != None:
			self.left.show()
		print(self.data, end= " ")
		if self.right != None:
			self.right.show()
	
	def inorder(node):
		if node != None:
			inorder(node.left)
			print(node,data,end=" ")
			inorder(node.right)
	def preorder(node):
		if node != None:
			print(node,data,end=" ")
			preorder(node.left)
			preorder(node.right)
	def postorder(node):
		if node != None:
			postorder(node.left)
			postorder(node.right)
			print(node,data,end=" ")
root = None
while True:	
	op = int(input("1. enter, 2. show ,3. inorder ,4. preorder ,5.postorder and 6. exit "))
	if op == 1:
		ele = int(input("Enter element "))
		if root == None:
			root = Tree(ele)
		else:
			root.add(ele)
	elif op == 2:
		if root == None:
			print("tree is empty")
		else:
			root.show()
			print()
	elif op == 3:
		if root == None:
			print("tree is empty")
		else:
			inorder(root)
			print()
	elif op == 4:
		if root == None:
			print("tree is empty")
		else:
			preorder(root)
			print()
	elif op == 5:
		if root == None:
			print("tree is empty")
		else:
			postorder(root)
			print()
	elif op == 6:
		break
	else:
		print("Invalid option")


