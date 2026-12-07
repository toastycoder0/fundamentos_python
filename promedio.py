cantidad_de_materias = int(input("Ingresa la cantidad de materias: "))
materias = []

for _ in range(1, cantidad_de_materias + 1):
    nueva_materia = input("Ingresa el nombre de la materia: ")
    materias.append(nueva_materia)

promedio = 0

for materia in materias:
    calificacion = int(input(f"Ingresa la calificacion de {materia}: "))
    promedio += calificacion

promedio /= len(materias)
print(promedio)

