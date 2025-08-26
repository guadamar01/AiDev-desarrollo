# crear un diccionario para almacenar info de productos: nombre, precio y stock
diccionario_productos1 = {
    "Nombre de su producto": "aceite",
    "Precio de el primer producto": 900,
    "Stock disponible": "25 unidades",
}

diccionario_productos2 = {
    "Nombre del segundo producto": "vinagre",
    "Precio del segundo": 1150,
    "Stock disponible": "25 unidades",
}

diccionario_productos3 = {
    "Nombre del tercer producto": "limón",
    "Precio de su producto": 250,
    "Stock disponible": "150 unidades",
}

diccionario_productos4 = {
    "Nombre del cuarto producto": "aceto balsámico",
    "Precio de este producto": 1500,
    "Stock disponible": "4 unidades",
}

diccionario_productos5 = {
    "Nombre de su producto": "lechuga mantecosa",
    "Precio de el mismo": 900,
    "Stock disponible": "25 unidades",
}

# transformar diccionarios a conjuntos
set1 = set(diccionario_productos1.values())
set2 = set(diccionario_productos2.values())
set3 = set(diccionario_productos3.values())
set4 = set(diccionario_productos4.values())
set5 = set(diccionario_productos5.values())

# encontrar elementos comunes y únicos

interseccion = set1.intersection(set5)
print (f"intersección: {interseccion}")

diferencia = set2.difference(set4)
print (f"La diferencia entre los productos yace en: {diferencia}")

for clave, valor in diccionario_productos3.items():
     print (f" clave: {clave}, valor {valor}")