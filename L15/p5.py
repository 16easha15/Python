import requests 
try:
	url = " https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=inr"
	res = requests.get(url)
	if res.status_code == 200:
		data = res.json()
		BITCOIN = data["bitcoin"]["inr"]
		print(BITCOIN)
	else:
		print("issue ",res.status_code)
except Exception as e:
	print("issue ",e)
 
