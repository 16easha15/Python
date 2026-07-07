#Wapp to find squareroot of number
#OOP
class SquareRoot:
	def __init__(self,num):
		self.num=num
	def show(self):
		print("num = ",self.num)
	def sqrt(self):
		if self.num >= 0 :
			sqrt = self.num**0.5
			print("Square Root of ",self.num," is ",round(sqrt,2))
		else:
			print("please enter +ve number ")
try:
	num = int(input("Enter Number "))
	s = SquareRoot(num)
	s.show()
	s.sqrt()
except ValueError:
	print("please enter numbers only ")
