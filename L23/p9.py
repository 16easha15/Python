#waoopp for class		 Student
#state 				rno,name,address,marks
#behaviour 			__init__(),show()
#				FindGrade()
#				m>80-->A
#				m>60-->B
#				else-->C

class Student:
	def __init__(self,rno,name,add,marks):
		self.rno=rno
		self.name=name
		self.add=add
		self.marks=marks
	def show(self):
		print("rno = ",self.rno)
		print("name = ",self.name)
		print("address = ",self.add)
		print("marks = ",self.marks)	
	def findGrade(self):
		if self.marks>80:
			print("A")
		elif self.marks>60:
			print("B")
		else:
			print("C")
rno = int(input("Enter Rollno: "))
name = input("Enter Name: ")
add = input("Enter Address: ")
marks = int(input("Enter Marks: "))
s = Student(rno,name,add,marks)
s.show()
s.findGrade()
	  











