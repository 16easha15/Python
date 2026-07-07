#wap to find square of number
#OOP

class Square:
	def __init__(self,num):
		self.num=num
	def show(self):
		print("num = ",self.num)
	def check(self):
		square = self.num**2
		print("square = ",round(square,2))
num = int(input("Enter Integer "))
s = Square(num)
s.show()
s.check()
