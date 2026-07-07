import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = pd.read_csv("onoff.csv")
months = data["months"]
online = data["online"]
offline = data["offline"]

x = np.arange(len(months))
plt.figure(figsize=(12,5))
plt.bar(x,online,width=0.25,label="Online")
plt.bar(x+0.25,offline,width=0.25,label="Offline")
plt.legend(fontsize=20,shadow=True)
plt.xticks(x,months)
plt.show()