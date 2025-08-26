import pandas as pd
import numpy as np

# Creamos un diccionario para simular los datos internos de la tienda de mascotas.
data_clientes = {
    # 'cliente_id': Un identificador único para cada cliente. Es una columna de referencia.
    'cliente_id': range(1, 101),
    # 'edad': La edad de los clientes. Se usa como una característica para predecir el churn.
    'edad': np.random.randint(20, 65, 100),
    # 'gastos_promedio': El gasto promedio por cliente. Podría indicar su nivel de compromiso.
    'gastos_promedio': np.random.uniform(10, 200, 100).round(2),
    # 'frecuencia_visitas': La cantidad de veces que un cliente visita la tienda. La baja frecuencia podría ser un indicador de churn.
    'frecuencia_visitas': np.random.randint(1, 10, 100),
    # 'churn': Esta es la variable objetivo (la que queremos predecir). '1' significa que el cliente se fue, '0' significa que se quedó.
    'churn': np.random.choice([0, 1], 100, p=[0.8, 0.2])
}
# Convertimos el diccionario 'data_clientes' en un DataFrame de pandas para poder manipularlo fácilmente.
df_clientes = pd.DataFrame(data_clientes)

# Creamos un diccionario para simular datos externos de la competencia.
data_competencia = {
    'producto': ['Alimento Perro', 'Juguete Gato', 'Snacks'],
    'precio_competencia': [25.5, 12.0, 5.75]
}

# Convertimos el diccionario 'data_competencia' en un DataFrame de pandas.
df_competencia = pd.DataFrame(data_competencia)

# Imprimimos el DataFrame de datos externos.
print("\nDatos de la competencia (externos):")
print(df_competencia)