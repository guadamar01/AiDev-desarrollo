"""
operadores lógicos 
and- or- not
"""
#and 
# A = 70
# B = True
# tiene_documento = True

# if A >= 18 and B <= 70:
#     print ("puede votar. ")
# else:
#     print ("no puede votar. ")

"""
Pongo and cuando necesito que:
varias condiciones se cumplan en simutáneo
"""

#operador Or

# tiene_entrada = True
# es_invitado = False

# if tiene_entrada or es_invitado:
#     print("Puede pasar.")
# else:
#     print ("No puede pasar.")

"""
no importa que escriba 100 condiciones que sean falsas
solo necesito una que sea verdadera
con eso me basta para que pueda pasar 
"""

#not 

# llueve = False
# if not llueve: 
#     print ("llueve.")
# else:
#     print ("No llueve.")

"""
not cambia la variable al buleano opuesto

invierte el valor lógico de la operación:
    si es false lo invierte a true, y si es true lo invierte a false

lo puedo usar cuando lo que este ejecutando, necesito que me cambie el valor 
en un solo punto

no se suele usar mucho
"""

#Def

"""
lo que hace es definir una función

"""

#Funciones
#Palabra reservada def # no puedo usar una variable llamada def

# estructura reservada de python

# def nombre_de_la_funcion(parametro1, parametro2): #acá se llama parámetro 
#     #cuerpo de la función
#     resultado = parametro1 + parametro2
#     print(f"Parametro 1: {parametro1} y Parámetro 2 {parametro2} Resultado: {resultado}")

# nombre_de_la_funcion(20, 15) #invoco a la función, acá se llama argumento 

def saludar(nombre):
    """
    Esta función saluda
    """
    return(f"Hola, {nombre}!")

print (saludar("Guada"))

#print vs return Una funcion debe tener 
# un return siempre que la situacion me lo
#  permita por IMPORTANTE el return marca el FIN DE LA FUNCION

# import math as p
# def calcular_area(radio):
#     """
#     Carlcula el área de un círculo
#     """
#     area = p.pi * radio ** 2
#     return area
   
# def duplicar_valor(valor):
#     """
#     Duplica un valor 
#     """
#     return valor * 2

# area_del_circulo = calcular_area(5)
# print(f"El área del círculo es: {area_del_circulo:.2f}")
# area_duplicada = duplicar_valor(area_del_circulo)
# print(f"El área duplicada es: {area_duplicada:.2f}")

# def operaciones(a, b):
#     suma = a + b
#     resta = a - b
#     return suma, resta
# suma, resta = operaciones(5, 3)
# print(f"Suma: {suma} y Resta: {resta}")

#Forma optimizada
"""
def operaciones(a, b):
    return a + b, a - b

suma, resta = operaciones(5, 3)

print(f"Suma: {suma} y Resta: {resta}")

def operaciones(a, b, c="Hola mundo"):
    return a + b, a - b, c
suma, resta, c = operaciones(5, 3, "Jose" )
print(f"Suma: {suma} y Resta: {resta} Mensaje: {c}")
"""

#Argumentos por Defecto
"""
Estos argumentos permiten que una función tenga valores predeterminados. Si no se pasa un valor para ese parámetro al llamar la función, se usará el valor por defecto.
Ejemplo con la función restar que tiene valores por defecto para a y b:
"""
# def restar(a=10, b=5):
#     return a - b
# # Llamada sin argumentos: se usan los valores por defecto (10 y 5)
# resultado1 = restar()
# print(resultado1) # Output: 5
# # Llamada con un solo argumento: el 2 se asigna a 'a' (por posición), y 'b' usa su valor por defecto (5)
# resultado2 = restar(2)
# print(resultado2) # Output: -3
# # Llamada con ambos argumentos: los valores por defecto son sobrescritos.
# resultado3 = restar(20, 10)
# print(resultado3) # Output: 10

#Funcion Recursiva
import time
def cuenta_regresiva(n):
    # Condición de parada (caso base):
    if n <= 0:
        print("¡Despegue!")
    # Caso recursivo:
    else:
        print(n)
        time.sleep(1)
        cuenta_regresiva(n - 1)
# Llamamos a la función para que cuente desde 5
cuenta_regresiva(10)