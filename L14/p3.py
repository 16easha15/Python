#record create 

from pymongo import *
from datetime import *

con = None
try:
	con = MongoClient("localhost",27017)
	db = con["kc18june26"]
	coll = db["reviews"]
	name = input("enter food name ")
	review = input("enter food review ")
	dt = datetime.now()
	doc = {"name":name,"review":review, "dt":str(dt)}
	coll.insert_one(doc)
	print("thank u for the review")
except Exception as e:
	print("issue ",e)
finally:
	if con is not None:
		con.close()