# 📒 Cheat sheet de Fundamentos de Python

Referencia rápida de sintaxis y conceptos de Python. Está pensada como material de apoyo del curso, así que no hace falta haberla visto en los ejercicios.

## Índice

1. [Lo esencial](#1-lo-esencial)
2. [Operadores y booleanos](#2-operadores-y-booleanos)
3. [Condicionales](#3-condicionales)
4. [Bucles](#4-bucles)
5. [Colecciones](#5-colecciones)
6. [Textos](#6-textos)
7. [Funciones](#7-funciones)
8. [Manejo de errores](#8-manejo-de-errores)
9. [Módulos](#9-módulos)
10. [Archivos](#10-archivos)
11. [Clases (POO básica)](#11-clases-poo-básica)
12. [Funciones integradas y comprensiones](#12-funciones-integradas-y-comprensiones)
13. [Buenas prácticas](#13-buenas-prácticas)
14. [Errores comunes](#14-errores-comunes)
15. [Terminal y entorno](#15-terminal-y-entorno)

---

## 1. Lo esencial

| Concepto | Ejemplo | Qué hace |
| --- | --- | --- |
| Comentario | `# soy un comentario` | El interpreter lo ignora; no afecta al código |
| Indentación | 4 espacios al inicio | Define el bloque de código. En Python no hay llaves |
| `print()` | `print("Hola", 3)` | Muestra uno o varios valores en pantalla |
| `input()` | `nombre = input("Nombre: ")` | Lee texto por teclado (siempre `str`) |
| Variable | `edad = 25` | Guarda un valor con un nombre |
| Constante | `PI = 3.14` | Valor que no cambia: en mayúsculas por convención |

### Tipos de datos

| Tipo | Ejemplo | Nota |
| --- | --- | --- |
| `int` | `25` | Entero |
| `float` | `3.14` | Con decimales |
| `str` | `"hola"`, `'hola'`, `"""multilínea"""` | Texto |
| `bool` | `True`, `False` | Booleano |
| `NoneType` | `None` | "Sin valor" |

```python
type(25)        # <class 'int'>
isinstance(25, int)   # True
```

### Conversión de tipos

```python
int("42")        # 42
float("3.14")    # 3.14
str(25)          # "25"
bool("")         # False
int("hola")      # ValueError: no se puede
```

### f-strings

```python
nombre = "Ana"
edad = 25
print(f"Hola {nombre}, tenés {edad} años")
print(f"{3.14159:.2f}")      # 3.14  (2 decimales)
print(f"{1000000:,}")        # 1,000,000  (separador de miles)
print(f"{'texto':>10}")      #   texto  (alineado a la derecha)
```

---

## 2. Operadores y booleanos

### Aritméticos

| Operador | Significado | Ejemplo |
| --- | --- | --- |
| `+` | Suma | `2 + 3` → `5` |
| `-` | Resta | `5 - 2` → `3` |
| `*` | Multiplicación | `3 * 4` → `12` |
| `/` | División (siempre `float`) | `7 / 2` → `3.5` |
| `//` | División entera | `7 // 2` → `3` |
| `%` | Módulo (resto) | `7 % 2` → `1` |
| `**` | Potencia | `2 ** 3` → `8` |

> Truco típico: los múltiplos de un número cumplen `n % k == 0`; los pares `n % 2 == 0`.

### Compuestos (acortan `x = x + 1`)

```python
x += 1      x -= 2      x *= 3
x /= 4      x //= 5     x %= 6     x **= 2
```

### Comparación

| Operador | Significado |
| --- | --- |
| `==` | Igual a |
| `!=` | Distinto de |
| `<` `<=` | Menor / menor o igual |
| `>` `>=` | Mayor / mayor o igual |

### Lógicos

| Operador | Significado |
| --- | --- |
| `and` | Ambas condiciones verdaderas |
| `or` | Al menos una verdadera |
| `not` | Invierte el valor |

```python
if 18 <= edad <= 65:      # encadenar comparaciones
    print("en edad")
```

### Booleanos y truthiness

`True`, `False`, y valores que Python considera "falsos": `0`, `0.0`, `""`, `[]`, `{}`, `()`, `None`. Todo lo demás es "verdadero".

```python
if nombres:          # la lista tiene elementos
    ...
if valor is None:    # para comparar con None usar 'is'
    ...
```

---

## 3. Condicionales

```python
if edad >= 18:
    print("mayor de edad")
elif edad >= 13:
    print("adolescente")
else:
    print("niño")
```

- Una ternaria (una línea): `estado = "mayor" if edad >= 18 else "menor"`.
- Con `and`/`or` se combinan condiciones: `if edad >= 18 and tiene_dni:`.
- Las condiciones se evalúan de arriba hacia abajo: la primera que da `True` se ejecuta y el resto se ignora.

---

## 4. Bucles

### `for`

```python
for fruta in ["manzana", "pera"]:
    print(fruta)

for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

range(2, 6)                 # 2, 3, 4, 5   (excluye el 6)
range(0, 10, 2)             # 0, 2, 4, 6, 8  (paso 2)
range(5, 0, -1)             # 5, 4, 3, 2, 1  (decreciente)
```

### `while`

```python
while intentos < 3:
    intentos += 1
```

### Control de flujo

| Sentencia | Qué hace |
| --- | --- |
| `break` | Sale del bucle completo |
| `continue` | Salta a la siguiente vuelta |
| `for ... else` | Ejecuta el `else` solo si el bucle NO cortó con `break` |

### Recorrer con posición y en parejas

```python
for posicion, fruta in enumerate(["manzana", "pera"], start=1):
    print(posicion, fruta)          # 1 manzana, 2 pera

for nombre, nota in zip(nombres, notas):
    print(nombre, nota)
```

---

## 5. Colecciones

| Colección | Sintaxis | Ordenada | Mutable | Duplicados |
| --- | --- | --- | --- | --- |
| Lista | `[1, 2, 3]` | ✅ | ✅ | ✅ |
| Tupla | `(1, 2, 3)` | ✅ | ❌ | ✅ |
| Diccionario | `{"a": 1}` | ✅ | ✅ | claves únicas |
| Conjunto | `{1, 2, 3}` | ❌ | ✅ | ❌ |

### Listas

```python
lista = [10, 20, 30]
lista[0]            # 10  (los índices empiezan en 0; [-1] es el último)
lista[0] = 99       # modificar
lista.append(40)    # agregar al final
lista.insert(1, 15) # insertar en la posición 1
lista.remove(20)    # eliminar por valor
lista.pop()         # elimina y devuelve el último
lista.sort()        # ordenar in place
lista.reverse()     # invertir in place
len(lista)          # cantidad de elementos
20 in lista         # comprobar existencia
```

Slicing (funciona igual en strings y tuplas): `lista[1:3]` (de la 1 a la 2), `lista[:3]` (desde el inicio), `lista[::2]` (cada 2).

### Tuplas

```python
coordenada = (10, 20)
x, y = coordenada        # desempaquetado
# no se puede hacer coordenada[0] = 5  → TypeError
```

Más rápidas que las listas y se usan para datos que no deben cambiar; son válidas como claves de diccionario (las listas no).

### Diccionarios

```python
persona = {"nombre": "Ana", "edad": 25}
persona["nombre"]           # obtener → "Ana"
persona.get("tel", "sin dato")  # sin error si no existe
persona["email"] = "a@b.com"    # agrega o modifica
persona.pop("edad")         # elimina
del persona["nombre"]       # elimina
for clave, valor in persona.items():   # recorrer
    print(clave, valor)
"nombre" in persona         # comprueba CLAVES, no valores
```

### Conjuntos (sets)

```python
a, b = {1, 2, 3}, {2, 3, 4}
a | b      # unión    {1, 2, 3, 4}
a & b      # intersección {2, 3}
a - b      # diferencia {1}
a.add(9)
```

Servir para eliminar duplicados: `list(set(lista))`.

---

## 6. Textos

| Método | Ejemplo | Resultado |
| --- | --- | --- |
| `upper()` / `lower()` | `"hola".upper()` | `"HOLA"` |
| `title()` / `capitalize()` | `"hola mundo".title()` | `"Hola Mundo"` |
| `strip()` | `"  hola  ".strip()` | `"hola"` (limpia extremos) |
| `split()` | `"a,b,c".split(",")` | `["a", "b", "c"]` |
| `join()` | `"-".join(["a", "b"])` | `"a-b"` |
| `replace()` | `"hola".replace("o", "0")` | `"h0la"` |
| `find()` | `"hola".find("la")` | `2` (o `-1` si no está) |
| `startswith()` / `endswith()` | `"hola".startswith("ho")` | `True` |
| `count()` | `"hola".count("l")` | `1` |
| `islower()` / `isupper()` | `"hola".islower()` | `True` |
| `isdigit()` | `"42".isdigit()` | `True` |
| `format()` | `"{}, {}".format("a", "b")` | `"a, b"` |

```python
len("hola")        # 4
"hola"[1]          # "o"
"hola"[1:3]        # "ol"
"hola" * 3         # "holaholahola"
```

> Regla de oro: los strings son **inmutables**. `s = s.replace(...)` crea uno nuevo, `s.upper()` no modifica `s`.

---

## 7. Funciones

```python
def saludar(nombre, saludo="Hola"):
    """Devuelve un saludo personalizado."""
    return f"{saludo}, {nombre}"

print(saludar("Ana"))                    # Hola, Ana
print(saludar("Ana", saludo="Hey"))      # keyword args
```

| Elemento | Ejemplo | Qué es |
| --- | --- | --- |
| `def` / `return` | ver arriba | Define la función y devuelve un valor (si no hay `return`, devuelve `None`) |
| Valor por defecto | `def f(x, veces=1)` | Parámetro opcional |
| Keyword args | `f(veces=3)` | Argumentos nombrados, en cualquier orden |
| `*args` | `def f(*numeros)` | Recibe N argumentos posicionales → tupla |
| `**kwargs` | `def f(**datos)` | Recibe N argumentos con nombre → dict |
| `lambda` | `lambda x: x * 2` | Función anónima de una sola línea (ideal en `sorted(key=...)`) |
| Scope | variables locales | Dentro de la función no se ve el exterior; `global x` lo evita (mejor pasar por parámetro) |
| Type hints | `def suma(a: int, b: int) -> int:` | Indican (no fuerzan) los tipos |
| Recursión | función que se llama a sí misma | Útil para problemas que se repiten en partes más chicas |

```python
# valores por defecto NO deben ser mutables (rompe con listas)
def agregar(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista
```

---

## 8. Manejo de errores

```python
try:
    edad = int(input("Edad: "))
except ValueError:
    print("Eso no es un número")
else:
    print(f"Tenés {edad} años")   # solo si no hubo error
finally:
    print("Fin")                   # siempre se ejecuta
```

| Excepción | Situación típica |
| --- | --- |
| `ValueError` | `int("abc")` |
| `TypeError` | `"2" + 2` |
| `ZeroDivisionError` | `10 / 0` |
| `IndexError` | `lista[99]` fuera de rango |
| `KeyError` | `dic["no_existe"]` (sin `get`) |
| `AttributeError` | `texto.append(1)` (no existe ese método) |
| `FileNotFoundError` | `open("no_existe.txt")` |

```python
raise ValueError("La edad no puede ser negativa")   # lanzar tu propio error
```

Regla: capturá solo los errores que sabés manejar; no uses `except:` a secas, esconde bugs reales.

---

## 9. Módulos

```python
import math
import random as rnd
from datetime import date

math.sqrt(16)         # 4.0
rnd.randint(1, 10)    # entero entre 1 y 10
date.today()
```

Útiles del estándar: `math`, `random`, `datetime`, `os`, `sys`, `json`, `re`, `pathlib`.

Un archivo puede ser módulo y script a la vez:

```python
def funcion_util():
    ...

if __name__ == "__main__":
    funcion_util()    # solo se ejecuta al correr el archivo directamente
```

Instalación de paquetes externos: `pip install requests`.

---

## 10. Archivos

```python
with open("datos.txt", "w", encoding="utf-8") as archivo:
    archivo.write("hola\n")

with open("datos.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()      # todo como string
    # lineas = archivo.readlines() # lista de líneas
```

| Modo | Qué hace |
| --- | --- |
| `"r"` | Leer (error si no existe) |
| `"w"` | Escribir (sobrescribe el archivo) |
| `"a"` | Agregar al final |

Siempre usar `with`: cierra el archivo aunque haya un error. Para JSON:

```python
import json
json.dump(datos, archivo, ensure_ascii=False, indent=4)  # guardar
datos = json.load(archivo)                               # leer
```

---

## 11. Clases (POO básica)

```python
class Perro:
    especie = "Canino"              # atributo de clase

    def __init__(self, nombre, edad=0):   # constructor
        self.nombre = nombre               # atributo de instancia
        self.edad = edad

    def ladrar(self):                      # método
        return f"{self.nombre} dice guau"

    def __str__(self):                     # cómo se muestra con print()
        return f"Perro({self.nombre}, {self.edad})"


class Cachorro(Perro):               # herencia simple
    def ladrar(self):                 # sobrescribe el método
        return "guau guau"
```

- `__init__` se ejecuta al crear el objeto: `mi_perro = Perro("Toby")`.
- `self` es la referencia al propio objeto (se escribe siempre).
- `__str__` hace que `print(objeto)` muestre algo legible.
- **Dataclass** (menos repetición) cuando solo guardás datos:

```python
from dataclasses import dataclass

@dataclass
class Estudiante:
    nombre: str
    nota: float = 0.0

print(Estudiante("Ana", 9.5))
```

---

## 12. Funciones integradas y comprensiones

```python
numeros = [5, 2, 8, 1]

len(numeros)        # 4          cantidad
sum(numeros)        # 16
min(numeros)        # 1
max(numeros)        # 8
sorted(numeros)     # [1, 2, 5, 8]  (devuelve una lista nueva)
sorted(numeros, reverse=True)      # [8, 5, 2, 1]
sorted(textos, key=len)            # ordenar por longitud
any([False, True])  # True       ¿alguno verdadero?
all([True, True])   # True       ¿todos verdaderos?
round(3.14159, 2)   # 3.14
abs(-5)             # 5
```

### Comprensiones (list / dict / set)

```python
dobles  = [x * 2 for x in numeros]
pares   = [x for x in numeros if x % 2 == 0]
cuadros = {x: x ** 2 for x in range(5)}
unicos  = {texto.lower() for texto in palabras}
```

Más legibles que un `for` con acumulador cuando la lógica es simple. Para demasiada complejidad, usar un bucle normal.

---

## 13. Buenas prácticas

- `snake_case` para variables, funciones y módulos; `CamelCase` para clases; `CONSTANTES` en mayúsculas.
- 4 espacios de indentación, máximo ~79–100 caracteres por línea (PEP 8).
- Docstrings en funciones y módulos: qué hacen, qué reciben, qué devuelven.
- Una función con una sola responsabilidad; nombres que describan (`calcular_promedio`, no `calc1`).
- No sobrescribir builtins: `list`, `str`, `sum`, `id`, `type`.
- Preferir `if nombre is None:` a comparar con `==`.
- Guard clause: invertir la condición y salir temprano en lugar de anidar bloques.

```python
# antes
if es_valido:
    if tiene_permiso:
        ejecutar()

# después
if not es_valido:
    return
if not tiene_permiso:
    return
ejecutar()
```

---

## 14. Errores comunes

| Trampa | Mal | Bien |
| --- | --- | --- |
| Argumento mutable por defecto | `def f(lista=[])` | `def f(lista=None)` + `if lista is None` |
| Copiar por referencia | `b = a` (muta el original) | `b = a.copy()` o `a[:]` |
| `==` vs `is` | `if x == None:` | `if x is None:` |
| Modificar mientras se itera | `for x in lista: lista.remove(x)` | iterar sobre `lista[:]` o crear otra lista |
| División | `7 / 2` → `3.5` | `7 // 2` → `3` (entera) |
| Precisión de decimales | `0.1 + 0.2 == 0.3` → `False` | `round(0.1 + 0.2, 1) == 0.3` |
| Olvidar `:` | `if x > 0` | `if x > 0:` |
| Mezclar sangrías | tabulador + espacios | solo 4 espacios (o solo tabuladores) |
| Strings "inmutables" | `s.upper()` esperando cambiar `s` | `s = s.upper()` |
| `input()` siempre es texto | `x * 2` con `input` → repetición | `int(input())` |

---

## 15. Terminal y entorno

```bash
python archivo.py            # ejecutar un script
python -i archivo.py         # quedarse en modo interactivo al terminar
python                       # REPL interactivo
python3                      # nombre habitual en Linux/macOS
```

Entorno virtual (dependencias aisladas por proyecto):

```bash
python3 -m venv venv             # crear
source venv/bin/activate         # activar (Windows: venv\Scripts\activate)
deactivate                       # salir
pip install requests             # instalar un paquete
pip freeze > requirements.txt    # guardar dependencias
pip install -r requirements.txt  # instalar desde el archivo
```

Estructura habitual de un proyecto:

```
proyecto/
├── venv/
├── requirements.txt
└── mi_modulo.py
```
