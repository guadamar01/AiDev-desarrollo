"""
Escribir un programa que pregunte al usuario una cantidad a invertir,
el interés anual y el número de años, 
y muestre por pantalla el capital obtenido en la inversión.
"""

# Solicitar al usuario la cantidad a invertir
cantidad_invertir = float(input("Introduce la cantidad a invertir: "))
# Solicitar al usuario el interés anual
interes_anual = float(input("Introduce el interés anual (en %): "))
# Solicitar al usuario el número de años
numero_anos = int(input("Introduce el número de años: "))
# Calcular el capital obtenido
capital_obtenido = cantidad_invertir * (1 + interes_anual / 100) ** numero_anos
# Mostrar el resultado
print(f"El capital obtenido tras {numero_anos} años es: {capital_obtenido:.2f}")