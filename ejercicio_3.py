import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

xs_1 = np.linspace(0,2*np.pi, 100)
ys_1 = np.sin(xs_1)

xs_2 = np.linspace(0,2*np.pi,100)
ys_2 = np.cos(xs_2)

xs_3 = np.random.randn(1000)


xs_4 = np.random.randn(1000)


fig, ax = plt.subplots(2,2)

ax[0,0].plot(xs_1, ys_1)
ax[0,0].set_title('funcion seno')
ax[0,1].plot(xs_2, ys_2)
ax[0,1].set_title('funcion coseno')
ax[1,0].hist(xs_3, bins=10)
ax[1,0].set_title('histograma 10 bins')
ax[1,1].hist(xs_4, bins=50)
ax[1,1].set_title('histograma 50 bins')

plt.tight_layout()
plt.show()
