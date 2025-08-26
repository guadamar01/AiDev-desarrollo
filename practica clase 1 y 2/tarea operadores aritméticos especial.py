"""
En un taller se quieren repartir 53 galletitas entre 8 niños 
quiero saber:
¿Cuántas galletitas le tocan a cada niño?(division entera)
¿Cuántas galletitas sobran sin repartir?(módulo)
¿Cuántas galletitas le corresponderían a cada uno si las repartieramos exactamente? (division normal)
"""
galletitas = 53
ninos = 8

galletita_por_nino = galletitas // ninos
galletitas_sobrantes =  galletitas % ninos
galletitas_exactas = galletitas / ninos

print(f"cada niño recibe {galletita_por_nino} galletitas")

print(f"sobran {galletitas_sobrantes} galletitas")

print(f"si las repartieramos exactamente, cada niño recibiría {galletitas_exactas} galletitas")

"""
EXPLICACIÓN FINAL:
// sirve para ajustar cálculos cuando no se permiten decimales
% sirve para saber el resto de una división o en este caso calcular sobras
/ sirve par dividir recursos de forma justa"""