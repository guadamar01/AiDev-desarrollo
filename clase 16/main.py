import numpy as np
print(np.__version__)

#temperaturas en °
# temps = np.array([20, 22, 23, 19, 25])
# print(f"Promedio: {np.mean(temps)}")
# print(f"Máximo: {np.max(temps)}")
# print(f"convertir en fahrenheit: {temp * 1.8 + 32}")

import pandas as pd




data = {
    "fruta": [
        "Banana", "Manzana", "Uvas", "Tangarina", "Naranja", "Limón", "Pera", "Durazno"
    ],
    "precio": [
        150, 1500, 200, 1000, 180, 120, 1000, 2200
    ],
    "cantidad": [
        40, 33, 25, 180, 150, 200, 45, 38,
        
        ]
}

df = pd.DataFrame(data)

print(df)

print(df.head())
print(f"Promedio de precios: {df['precio'].mean()}")