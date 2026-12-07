alumnos = [
    {"nombre": "Luis", "calificacion": 100},
    {"nombre": "Miguel", "calificacion": 80},
    {"nombre": "Karla", "calificacion": 70},
    {"nombre": "Denisse", "calificacion": 90},
]


def ver_alumnos(alumnos):
    texto = "\n"
    for alumno in alumnos:
        texto += f"Nombre:{alumno['nombre']}\nCalificación:{alumno['calificacion']}\n\n"
    return texto


def obtener_promedio_grupal(alumnos):
    promedio = 0
    for alumno in alumnos:
        promedio += alumno["calificacion"]
    promedio /= len(alumnos)
    return promedio


while True:
    print("""
Menú:
1) Ver alumnos
2) Obtener promedio grupal
3) Salir
""")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        print(ver_alumnos(alumnos))
    elif opcion == "2":
        print(obtener_promedio_grupal(alumnos))
    elif opcion == "3":
        print("Saliendo...")
        break
    else:
        print(f"La opción {opcion} ingresada no es valida")
