palabras = ["trabajo", "sol", "sal", "programación"]
mas_larga = ""

for palabra in palabras:
    if len(palabra) > len(mas_larga):
        mas_larga = palabra

print(mas_larga)
