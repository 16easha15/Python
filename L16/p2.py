#line chart for Website visitors over 5 days

import matplotlib.pyplot as plt
import pandas as pd

#data
data = pd.read_csv("ek.csv")
days = data["days"]
visitors = data["visitors"]

#code
plt.figure(figsize=(12,5))
plt.plot(days,visitors,linewidth=10,marker="o",markersize=20,markerfacecolor="black")
plt.xlabel("Days")
plt.ylabel("Number of Visitors")
plt.title("Easha Mcq App")
plt.grid()
#plt.savefig("MCQ_App.pdf")
#plt.savefig("MCQ_App.png")
plt.show()