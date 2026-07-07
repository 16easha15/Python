#waoopp for class		Employee
#state				id ,name,salary
#behavior 			__init__(),show(),computeTax()
#				>50k-->10%tax else 5% tax

class Employee:
	def __init__(self,id,name,salary):
		self.id=id
		self.name= name
		self.salary=salary
	def show(self):
		print("id = ",self.id)
		print("name = ",self.name)
		print("salary = ",self.salary)
	def computeTax(self):
		if self.salary > 50000:
			amt = self.salary*0.10
		else :
			amt = self.salary*0.05
		print("Tax Amount = ",amt)

try:
	id = int(input("Enter Emp id: "))
except ValueError:
	print("invalid Emp id  ")
	exit()
if  id <=0 :
	print("emp id should be min 1")
	exit()

name = input("Enter Name: ")
if name == "":
	print("name cannot be empty ")
	exit()
if not name.replace(" ","").isalpha():
	print("name should contain only alphabets ")
	exit()

try:
	salary = float(input("Enter Emp Salary: "))
except ValueError:
	print("Invalid Salary")
	exit()

if salary < 12000:
	print("salary should be min 12k")
	exit()

e = Employee(id,name,salary)
e.show()
e.computeTax()
	

