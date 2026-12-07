while True:
  print("""
  1) Opción 1
  2) Opción 2
  3) Opción 3
  """)

  opcion = input("Ingresa una opción: ")

  if opcion == "1":
    print("Seleccionaste la opcion 1")
    break
  elif opcion == "2":
    print("Seleccionaste la opcion 2")
    break
  elif opcion == "3":
    print("Seleccionaste la opcion 3")
    break
  else:
    print(f"La opcion {opcion} seleccionada no es valida")

