#wapf to receive radius and return area & circumference of circle

def compute(radius):
	area = 3.14**radius
	circum = 2*3.14*radius
	return area,circum

radius = float(input("enter radius "))
if radius > 0:
	area,circum = compute(radius)	
	print("area = ",round(area,2))
	print("circumference = ",round(circum,2))
else:
	print("Invalid radius")