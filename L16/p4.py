#singleline
import matplotlib.pyplot as plt
import pandas as pd


#data
data = pd.read_csv("prodsale.csv")
products = data["products"]
sales = data["sales"]

#code
plt.figure(figsize=(13,6))
plt.bar(products,sales,width=0.25,color=["yellow","blue","green","orange","purple"])
plt.xlabel("Products")
plt.ylabel("Sales")
plt.title("Product sale Record")
plt.show()