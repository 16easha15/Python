# Data Visualization

#line chart for Website visitors over 5 days

import matplotlib.pyplot as plt

#data
days = ["Mon","Tue","Wed","Thu","Fri"]
visitors = [120,150,130,180,200]

#code
plt.figure(figsize=(13,5))
plt.plot(days,visitors,linewidth=10,marker="o",markersize=20,markerfacecolor="black")
plt.xlabel("Days")
plt.ylabel("Number of Visitors")
plt.title("Easha Mcq App")
plt.grid()
plt.savefig("MCQ_App.pdf")
plt.savefig("MCQ_App.png")
plt.show()