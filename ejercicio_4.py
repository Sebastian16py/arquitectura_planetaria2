import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('penguins')

sns.kdeplot(data=df, x= 'bill_length_mm', y ='bill_depth_mm', fill='True', hue='species')
plt.grid()
plt.show()

