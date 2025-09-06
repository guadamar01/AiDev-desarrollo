# Pedir frase al usuario
frase = input("Escribí una frase: ")

# Eliminar espacios al inicio y final
frase_limpia = frase.strip()

# Mostrar en mayúsculas
print(frase_limpia.upper())

# Convertir en lista de palabras
lista_de_palabras = frase_limpia.split()
print(lista_de_palabras)

# Unir con guion bajo
slug = "_".join(lista_de_palabras)
print(slug)
