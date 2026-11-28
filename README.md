# Fundamentos de Python

Repositorio de prácticas del curso de **Fundamentos de Python**. Cada ejercicio se encuentra en un archivo `.py` independiente que se puede ejecutar directamente desde la terminal.

## Ejercicio — Clase 1

📄 **Archivo:** [`tabla_de_multiplicar.py`](tabla_de_multiplicar.py)

El programa le pide al usuario un número por teclado e imprime su tabla de multiplicar del 1 al 9.

### Cómo ejecutarlo

```bash
python tabla_de_multiplicar.py
```

### Ejemplo de salida

```text
Ingresa el número de tabla a generar: 7
Tabla de multiplicar del 7
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
```

## Introducción a los fundamentos

Los fundamentos de Python son los conceptos básicos sobre los que se construye cualquier programa: **variables** para guardar información, **entrada y salida de datos** para interactuar con el usuario, **conversión de tipos** para trabajar con distintos tipos de datos, **estructuras de control** (como el bucle `for`) para repetir acciones y **f-strings** para mostrar mensajes con valores dentro.

Este primer ejercicio los reúne todos en un solo archivo: recibes un dato, lo transformas, lo repites varias veces y muestras el resultado.

## Explicación del programa

```python
numero_de_tabla = int(input("Ingresa el número de tabla a generar: "))

print(f"Tabla de multiplicar del {numero_de_tabla}")

for multiplicador in range(1, 10):
    resultado = multiplicador * numero_de_tabla
    print(f"{numero_de_tabla} x {multiplicador} = {resultado}")
```

Paso a paso:

1. **`input("Ingresa el número de tabla a generar: ")`** muestra el mensaje y espera lo que escriba el usuario. Siempre devuelve **texto** (`str`), por ejemplo `"7"`.
2. **`int(...)`** convierte ese texto en un número entero para poder hacer cuentas con él. Sin esta conversión, `7 * 1` daría `"77"` (texto repetido) en lugar de `7`.
3. **`print(f"Tabla de multiplicar del {numero_de_tabla}")`** imprime el encabezado. La `f` antes de las comillas permite meter valores dentro del texto con llaves `{}`.
4. **`for multiplicador in range(1, 10):`** repite el bloque de código que sigue. `range(1, 10)` genera los números del 1 al 9 (el 10 no se incluye). En cada vuelta, `multiplicador` toma un valor nuevo: 1, 2, 3… hasta 9.
5. **`resultado = multiplicador * numero_de_tabla`** calcula el producto y lo guarda en la variable `resultado`.
6. **`print(f"{numero_de_tabla} x {multiplicador} = {resultado}")`** muestra la línea de la tabla, por ejemplo `7 x 3 = 21`.

## Mini cheat sheet

| Concepto       | Ejemplo del código                   | ¿Qué hace?                                      |
| -------------- | ------------------------------------ | ----------------------------------------------- |
| Variable       | `numero_de_tabla = ...`              | Guarda un valor con un nombre para reutilizarlo |
| `input()`      | `input("Ingresa...")`                | Pide datos por teclado (devuelve texto, `str`)  |
| `int()`        | `int(...)`                           | Convierte texto a número entero (`int`)         |
| Asignación     | `resultado = multiplicador * numero` | Calcula un valor y lo guarda                    |
| `f-string`     | `f"{numero} x {mul} = {res}"`        | Incrusta variables dentro de un texto           |
| `print()`      | `print(...)`                         | Muestra algo en pantalla                        |
| `for`          | `for multiplicador in ...`           | Repite un bloque de código                      |
| `range(1, 10)` | `range(1, 10)`                       | Genera los números del 1 al 9 (excluye el 10)   |
| Operador `*`   | `multiplicador * numero`             | Multiplica dos números                          |
