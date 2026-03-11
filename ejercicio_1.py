import numpy as np
tiempo=np.linspace(0,10,10000)
senal=(2*np.pi*5*tiempo)*np.exp(-tiempo/3)

# Usando la mascara
mascara = senal > 0.5
tiempos_altos = tiempo[mascara]
flujo_total = np.sum(senal[mascara])

print('El flujo es de :', flujo_total)
