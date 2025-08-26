#vamos a usar la API pública de JSONPLaceholder para obtener datos de prueba 
import sys
print("Python ejecutándose desde:", sys.executable)

import requests 

#1. definir la URL (endpoint) a la que vamos a consultar.
#en este caso, querreemos obtener la lista de "to-dos" (tareas)
url = "https://jsonplaceholder.typicode.com/todos"

#hacemos una solicitud GET a la API
response = requests.get(url)

#3. verificamos el código de estado de la respuesta
# un código 200 significa que la solicitud fue exitosa 
if response.status_code == 200:
    #4. convertimos la respuesta JSON en un objeto de python (una lista de diccionarios)
    datos = response.json()

    #5. mostramos los primeros 5 resultados para no saturar la pantalla
    print("Primeras 5 tareas obtenidas de la API: ")
    for tarea in datos [ :5:]: 
        print (f"- ID: {tarea['id']}, Título: {tarea['title']}, Completada: {tarea['completed']}")
else:
    print(f"Error al consultar la API. Código de estado: {response.status_code}")