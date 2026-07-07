#wap to find number is even or odd
#OOP-->Object Oriented Programming

class EvenOdd:
	def __init__(self,num):
		self.num = num
	
	def show(self):
		print("num = ",self.num)

	def check(self):
		if self.num % 2 == 0:
			print("even")
		else:
			print("odd")
num = int(input("Enter Integer "))
e = EvenOdd(num)
e.show()
e.check()