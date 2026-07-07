#Single Inheritance

class Person:
	def __init__(self,id,name):
		self.id = id
		self.name = name
	def show(self):
		print("id = ",self.id)
		print("name = ",self.name)
class Student(Person):
	def __init__(self,id,name,marks):
		super().__init__(id,name)
		self.marks = marks
	def show(self):
		super().show()
		print("marks = ",self.marks)
p=Person(10,"amit")
p.show()
s = Student(20,"Neha",50)
s.show()
		