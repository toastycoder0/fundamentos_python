# Fundamentos de Python

Repositorio de prácticas del curso de **Fundamentos de Python**. Cada ejercicio se encuentra en un archivo `.py` independiente que se puede ejecutar directamente desde la terminal.

## Introducción a los fundamentos

Los fundamentos de Python son los conceptos con los que se construye cualquier programa. Python se distingue por ser simple y legible: los bloques de código se definen por **indentación** (sangría), no por llaves.

- **Variables y tipos de datos**: guardar información en `int`, `float`, `str` y `bool`, con conversión de tipos cuando hace falta.
- **Entrada y salida**: `input()` y `print()`, con **f-strings** para armar los mensajes.
- **Operadores**: aritméticos, de comparación y lógicos, más los compuestos (`+=`, `*=`).
- **Condicionales**: `if` / `elif` / `else` para tomar decisiones a partir de condiciones `True` / `False`.
- **Bucles**: `for` y `while` para repetir acciones, con patrones como contadores y acumuladores.
- **Colecciones**: listas, tuplas, diccionarios y conjuntos para agrupar datos.
- **Textos**: métodos como `upper()`, `split()` o `replace()` para manipular `str`.
- **Funciones, módulos, manejo de errores y clases**: para organizar programas más grandes.

Con esas piezas ya se pueden escribir programas completos: leer datos, tomar decisiones, repetir tareas, guardar resultados y mostrarlos. Los ejercicios del repositorio las van incorporando clase a clase; para el detalle de sintaxis, ver el [cheat sheet](CHEATSHEET.md).

## Ejercicios

| Clase | Ejercicio | Archivo |
| --- | --- | --- |
| 1 | Tabla de multiplicar | [`tabla_de_multiplicar.py`](tabla_de_multiplicar.py) |
| 2 | Factorial de un número | [`factorial.py`](factorial.py) |

## Cómo ejecutarlos

**Requisitos:** Python 3.10 o superior.

Desde la carpeta del proyecto, pasá el nombre del script que quieras correr a `python`:

```bash
python <nombre_del_archivo>.py
```

Por ejemplo:

```bash
python tabla_de_multiplicar.py
python factorial.py
```

Los programas piden los datos por teclado: escribí el valor y presioná **Enter**.

> **Nota:** si usás un entorno virtual (`venv`), activalo primero con `source venv/bin/activate` para que `python` apunte a la versión del proyecto.

## Cheat sheet

Referencia completa de sintaxis y conceptos: [`CHEATSHEET.md`](CHEATSHEET.md).

Cubre lo esencial del lenguaje, operadores y booleanos, condicionales, bucles, colecciones (listas, tuplas, diccionarios, conjuntos), textos, funciones, manejo de errores, módulos, archivos, clases, funciones integradas, buenas prácticas, errores comunes y el uso de la terminal con `venv` y `pip`.
