#Data Persistence
from pickle import dump,load
import os

fn="DATA.txt"

class Student:
	def __init__(self,rno,name,address,marks):
		self.rno=rno
		self.name=name
		self.address=address
		self.marks=marks

	def show(self):
		print("Rno = ",self.rno)
		print("name = ",self.name)
		print("address = ",self.address)
		print("marks = ",self.marks)
	
	def findGrade(self):
		if self.marks > 80:
			print("Grade A")
		elif self.marks > 60:
			print("Grade B")
		else:
			print("Grade C")
data = {}

if os.path.exists(fn):
	f = open(fn,"rb")
	data = load(f)
	f.close()
while True:
	op = int(input("1. create,2. show and 3. exit "))
	if op == 1:
		rno = int(input("Enter Rno "))
		if data.get(rno) == None:
			name = input("Enter Name ")
			address = input("Enter Address ")
			marks = int(input("Enter marks "))
			s = Student(rno,name,address,marks)
			data[rno] = s
		else:
			print(rno,"already exists")
	elif op == 2:
		rno = int(input("Enter rno "))
		if data.get(rno) == None:
			print(rno,"does not exists ")
		else:
			data.get(rno).show()
			data.get(rno).findGrade()
	elif op == 3:
		f = open(fn,"wb")
		dump(data,f)
		f.close()
		break
	else:
		print("Invalid option")