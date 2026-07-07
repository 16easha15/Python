#waoopp for class circle
# var/state radius
# method / behaviour __init__(),show(),area(),circumference()

class Circle():
	def __init__(self,radius):
		self.radius = radius
	def show(self):
		print("radius = ",self.radius)
	def area(self):
		area = 3.14*self.radius**2
		print("Area = ",round(area,2))
	def circumference(self):
		circumference = 2*3.14*self.radius
		print("Circumference = ",round(circumference,2))
radius = int(input("Enter Radius "))
if radius > 0:
	c = Circle(radius)
	c.show()
	c.area()
	c.circumference()
else:
	print("Invalid Radius")

#class --> encapsulation
#object --> instantiation
#__init__() -->initialization