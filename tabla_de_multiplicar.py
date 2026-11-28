numero_de_tabla = int(input("Ingresa el número de tabla a generar: "))

print(f"Tabla de multiplicar del {numero_de_tabla}")

for multiplicador in range(1, 10):
    resultado = multiplicador * numero_de_tabla
    print(f"{numero_de_tabla} x {multiplicador} = {resultado}")
