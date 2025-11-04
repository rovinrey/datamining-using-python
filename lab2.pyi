import pandas as pd
import matplotlib.pyplot as plt

seattle_weather = pd.read_csv('seattle_weather.csv')
austin_weather = pd.read_csv('austin_weather.csv')

fig, ax = plt.subplots()


ax.plot(seattle_weather["MONTH"], seattle_weather["MLY-PRCP-NORMAL"]) 
ax.plot(austin_weather["MONTH"], austin_weather["MLY-PRCP-NORMAL"])
            
ax.set_xlabel("Time (Months)") 
ax.set_ylabel("Precision (inches)")
ax.set_title("Weather pattern in Austin and Seattle")

plt.show()