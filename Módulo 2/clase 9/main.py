
# colores = { "rojo", "azul", "verde", "rosa" }


# print (colores)

# conjunto_vacio = set ()
# print(type(conjunto_vacio))

# colores = { "rojo", "azul", "verde", "rosa" }

# colores.add("negro".lower())

#colores.discard("verde") #.discard no lanza error si no esta
# colores.remove("amarillo") #elimina lo que pide pero tira error si no esta 
# print (colores) 

# elemento = colores.pop("azul") #no puedo dar ni indice ni elemento a .pop en un set
# print (colores)

# colores.clear()
# print(colores)

#si necesito un conj que este ordenado , no uso set, uso una lista ordenada

# conjunto_a = {"rojo", "verde", "azul"}
# conjunto_b = {"azul", "violeta", "amarillo"}

# #vamos a ver la union

# union = conjunto_a.union(conjunto_b)
# print(f"Union: {union}")

# A = {"rojo", "verde", "azul"}
# B = {"azul", "violeta", "amarillo"}

# #vamos a ver la union

# union = A.union(B)
# print(f"Union: {union}")

#otra forma de usar union   
# onjunto_a = {"rojo", "verde", "azul"}
# conjunto_b = {"azul", "violeta", "amarillo"}

# #vamos a ver la union
# # Union de operador en un set
# union = onjunto_a | conjunto_b
# print(f"Union: {union}")

# A = {"rojo", "verde", "azul"}
# B = {"azul", "violeta", "amarillo"}

# interseccion = A.intersection(B)
# print(f"Intersección: {interseccion}")

# A = {"rojo", "verde", "azul"}
# B = {"azul", "violeta", "amarillo"}

# interseccion = A & B
# print(f"Intersección: {interseccion}")

#diferencia
# A = {"rojo", "verde", "azul"}
# B = {"azul", "violeta", "amarillo"}

# diferencia = A - B
# diferencia_bis = A.difference(B)
# print(f"Intersección: {diferencia_bis}")


#tareaaa 
# A = {"rojo", "blanco", "azul"}
# B = {"violeta", "dorado"}

# union = A.union(B)
# union.discard("celeste")
# union.discard("blanco")
# union.discard("dorado")

# print(f"Unión: {union}")

#Diccionarios

diccionario = {"Nombre": "Guadalupe Martellotta", "Edad": 20, "Nacimiento": "28/08/2004", "Hobbie": "Lectura", "Comida": "estofado"}

#conocido como un json  / par clave - valor
# diccionario_bien_definido = {
#     "Nombre": "Guadalupe Martellotta", #key == Nombre / Value == Guadalupe Martellotta
#     "Edad": 20, 
#     "Nacimiento": "28/08/2004", 
#     "Hobbie": "Lectura", 
#     "Comida": "estofado"
# }

# for clave in diccionario_bien_definido:
#     print (f"clave: {clave}")

#print (diccionario_bien_definido)

# diccionario_bien_definido = {
#     "Nombre": "Guadalupe Martellotta", #key == Nombre / Value == Guadalupe Martellotta
#     "Edad": 20, 
#     "Nacimiento": "28/08/2004", 
#     "Hobbie": "Lectura", 
#     "Comida": "estofado"
# }

# for clave, valor in diccionario_bien_definido.items():
#     print (f" item clave: {clave}, item valor {valor}")


diccionario_bien_definido = {
    "Nombre": "Guadalupe Martellotta", #key == Nombre / Value == Guadalupe Martellotta
    "Edad": 20, 
    "Nacimiento": "28/08/2004", 
    "Hobbie": "Lectura", 
    "Comida": "estofado"
}

print (diccionario_bien_definido["Nombre"])
print (diccionario_bien_definido.keys())
print (diccionario_bien_definido.values())