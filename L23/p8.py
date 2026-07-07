#waoopp for class Rectangle
#state length,breadth
#behaviour __init__(),show(),area(),perimeter()

class Rectangle:
	def __init__(self,length,breadth):
		self.length=length
		self.breadth=breadth
	def show(self):
		print("Length = ",self.length)
		print("breadth = ",self.breadth)
	def area(self):
		area = self.length*self.breadth
		print("Area = ",round(area,2))
	def perimeter(self):
		perimeter = 2*(self.length+self.breadth)
		print("Perimeter = ",round(perimeter,2))
length = int(input("Enter Length "))
b readth = int(input("Enter Breadth "))
if length>0 and breadth>0:
	r = Rectangle(length,breadth)
	r.show()
	r.area()
	r.perimeter()
else:
	print("Invalid Length or Breadth")
