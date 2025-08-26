# condicionales if - elif - else

#primer punto importante es que se una condicion se ejecuta si se cumple
# no puede existir un elif sin un if o un else sin un if

# binario 0 y 1:
# true== 1
#false == 0 
# edad = int(input("ingrese su edad :"))

# if edad == 15:
# #es lo mismo que poner if edad == True
# #bueeno en realidad no porque edad no es booleano 
#     print("es un menor de edad.")
# # si no quiero que lo detecte pongo edad = "", comillas pegadas
# #si pongo un espacio entre las comillas va a detectar un valor y se cumplirá la condición
# elif edad == 21: 
#     print("es un mayor de edad.")
# else:
#     print ("ni idea.")
#     print ("Hola mundo. ")


#OPERADORES RACIONALES: != == <= >= < >

"""
== Igual que
!= Diferente que
< menor que
> mayor que
<= menor o igual que
>= mayor o igual que

"""

# A = 10

# B = 10

# if A == B:
#     print ("son iguales")
#     condicion = int(input("Ingrese un 3: "))
#     if condicion == 3:
#         print ("esta mal. ")
#         condicion = int(input("Ingrese un 8: "))
#         if condicion == 8:
#              print ("Está bien")
#         else: 
#              print ("pone bien los deditos")
#     else: 
#         print("la instrucción es clara, no seas mamerto y pone un 3")
# else: 
#     print("son diferentes")

# Bucle while

# contador = 0

# while contador < 5:
#     print (f"contador: {contador}")
#    #contador = contador + 1
#     contador += 1
#     if contador == 3:
#         print (f"el contador es 3, qué  va a pasar?")
#         break 
       #contador -= 1
        # contador -= 1 crea un loop infinito

# para cortar el loop infinito
# le sumamos + 1
    
# else:
#     print ("No entra a na")

# Bucle for
# texto = ["cadena"]
# #variable de iteración i 
# for i in texto [0]:
#     print ("INTERMEDIO. ")
#     print(i)    
#lo que pasará es que se ejecuta intermedio y después c, intermedio a, intermedio d, etc... hasta terminar con la palabra

#frutas = ["Naranja", "Tanjarina", "Pera"]
# frutas 2 y otra lista de frutas no funciona pprque es una lista

# for i in range (len(frutas)):

# range siempre espera un número entero == int
# for i in range (1, 10 +1, 2):
#     print (i)  

# for i in range (1, 10):
#     if i == 3:
#         continue #salta una iteración   
#     print (f"Iteración: {i}")

nombres = ["Ana", "Luis", "Juan"]

for i, nombre in enumerate (nombres): #enumera el valor e indica el nombre
    print (i, nombre)
     