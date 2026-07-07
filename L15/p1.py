import requests 
print("Welcome to Live CC App")
try:
	url = " https://v6.exchangerate-api.com/v6/4f11c39f5837aa8debebf47a/latest/USD"
	res = requests.get(url)
	#print(res)
	data = res.json()
	#print(data)

	DOLLAR = data["conversion_rates"]["INR"]
	aid =  float(input("Enter Amount in $"))
	air = aid * DOLLAR
	msg = "₹ " + str(round(air,2))
	print(msg)
except Exception as e:
	print("issue ",e)
print("Thank You")
