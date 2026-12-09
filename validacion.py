while True:
    numero = input("Ingresa un número: ")

    try:
        numero = int(numero)
        print(f"Tu numero es {numero}")
        break
    except ValueError:
        print(f"El valor '{numero}' no es valido")
