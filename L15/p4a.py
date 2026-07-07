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
			print()
			print(quote)
			print("-" * 30)
			print(author)
			for i in range(10,0,-1):
				print("\rNext Msg in ",i,"seconds ",end=" ",flush=True)
				sleep(1)
		else:
			print("issue ",res.status_code)
	except Exception as e:
		print("other issue ",e)