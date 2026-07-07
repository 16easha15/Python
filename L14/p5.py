from pyrebase import *

firebaseConfig = {
	"apiKey": "AIzaSyBiWfB6ErQtJdHcB9PQW02j1REzF5ht_FU",
	"authDomain": "kcreview-83a63.firebaseapp.com",
	"databaseURL": "https://kcreview-83a63-default-rtdb.firebaseio.com",
	"projectId": "kcreview-83a63",
	"storageBucket": "kcreview-83a63.firebasestorage.app",
	"messagingSenderId": "452870464786",
	"appId": "1:452870464786:web:9afb4db7cc10f0037c3fcb"
}

fb = initialize_app(firebaseConfig)
db = fb.database()

try:
	name = input("enter food name ")
	review = input("enter food review ")
	doc = {"name":name, "review":review}
	db.child("reviews").push(doc)
	print("thank u for the review ")
except Exception as e:
	print("issue ", e)