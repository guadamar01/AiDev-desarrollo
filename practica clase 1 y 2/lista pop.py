cosas_a_evitar = [
    "comunicar de forma negativa",
    "comer en exceso",
    "dejar de aprender",
    "dejar de hacer ejercicio",
    "dejar de ahorrar",
    "dejar de soñar",
    "dejar de trabajar en equipo",
    "dejar de usar protector solar",
    "discutir sin escuchar",
    ]

pop = cosas_a_evitar.pop(6)
print("Cosas a evitar: ", cosas_a_evitar)

nueva_actividad = "dejar de procrastinar"
cosas_a_evitar.insert(6, nueva_actividad)
print("Cosas a evitar actualizadas: ", cosas_a_evitar)

actividad_eliminada = cosas_a_evitar.remove("discutir sin escuchar")
print("ahora actualizamos la lista eliminando una actividad: ", cosas_a_evitar)