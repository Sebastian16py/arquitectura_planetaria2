# Importamos las librerias
import numpy as np
import pandas as pd

# Creacion de datos
df = pd.DataFrame({
	'Objeto': ['estrella', 'galaxia', 'estrella', 'cumulo', 'estrella'],
	'B_mag': [np.nan,2,4,5,5],
	'V_mag': [1,0,-1,3,np.nan]
	})

df['color_bv'] = df['B_mag']-df['V_mag']

df_limpio= df.dropna()
minimo = df_limpio.loc[df_limpio['color_bv'].idxmin()]
print('El minimo esta en: ', minimo)
