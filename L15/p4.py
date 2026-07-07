import requests
from time import sleep

while True:
	try:
	
		url = "https://motivational-spark-api.vercel.app/api/quotes/random"
		res = requests.get(url)
		if res.status_code == 200:
			data = res.json()
			quote = data["quote"]
			author = data["author"]
			print(quote)
			print("-" * 30)
			print(author)
			sleep(15)
		else:
			print("issue ",res.status_code)
	except Exception as e:
		print("other issue ",e)


	