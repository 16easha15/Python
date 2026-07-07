import matplotlib.pyplot as plt
import pandas as pd


#data
data = pd.read_csv("website.csv")
weeks = data["weeks"]
organic = data["organic"]
social = data["social"]
ads = data["ads"]

#code

plt.figure(figsize=(13,6))
plt.plot(weeks,organic,linewidth=5,marker="o",markersize=15,markerfacecolor="black",label="Organic")
plt.plot(weeks,social,linewidth=5,marker="s",markersize=15,markerfacecolor="black",label="Social")
plt.plot(weeks,ads,linewidth=5,marker="p",markersize=20,markerfacecolor="black",label="ads")
plt.legend(fontsize=20,shadow=True)
plt.xlabel("Weeks")
plt.ylabel("No of Visitors")
plt.title("Website Visitors Record")
plt.grid()
#plt.savefig("WR.pdf")
#plt.savefig("WR.png")
plt.show()