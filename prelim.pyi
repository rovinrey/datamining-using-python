import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

prelim = pd.read_csv('prelim.csv')

fig, ax =plt.subplots()

# bar chart 
ax.bar(prelim['Country'] , prelim['Total'])
ax.set_xlabel("Country") 
ax.set_ylabel("Total medals")

# bar chart to show the distribution of gold silver and bronze
ax.bar(prelim['Country'] , prelim['Total'])
ax.set_xlabel("Country") 


plt.show()