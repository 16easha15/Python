#wapp for state:capital dictionary

data = {
	"maharashtra":"mumbai",
	"goa":"chandigarh",
	"punjab":"chandigarh",
	"assam":"dispur"
}
while True:
	op=int(input("1 check and 2 exit "))
	if op == 1:
		state = input("Enter State Name ")
		state = state.lower()
		if data.get(state) == None:
			print("State not in data")
		else:
			print(data.get(state))
	elif op == 2:
		break
	else:
		print("Invalid Input")