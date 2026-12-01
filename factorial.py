numero = int(input("Ingresa un número: "))
factorial = 1

for previo in range(1, numero + 1):
    factorial *= previo

print(f"El factorial de {numero} es: {factorial}")
