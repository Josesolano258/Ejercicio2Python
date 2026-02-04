# 🎓 Ejercicio 2: Sistema de Alumnos (Python)

Este ejercicio es **clásico de examen** 🧠🔥. Si entiendes la lógica, puedes resolver cualquier variación que te pongan.

---

## 📌 Contexto

Una academia necesita un sistema en Python para **registrar alumnos y gestionar sus notas finales**, usando **persistencia en archivos JSON**.

El programa debe funcionar por **menú interactivo**, ser tolerante a errores y validar correctamente los datos.

---

## 🎯 Objetivo del Ejercicio

Aplicar:

* Listas de diccionarios
* Manejo de archivos JSON
* Validación de datos
* Uso de `try-except`
* Lógica de búsqueda y modificación

Como si fuera un **sistema real** 💼

---

## 🧠 Requerimientos Funcionales

### 1️⃣ Cargar datos

* Al iniciar el programa, leer `alumnos.json`
* Si el archivo **no existe**, crear una lista vacía
* Informar al usuario

---

### 2️⃣ Agregar Alumno

Solicitar:

* **Nombre** → `string`
* **Edad** → `int ≥ 0`
* **Nota final** → `float entre 0 y 10`

Validaciones obligatorias:

* Edad no negativa
* Nota entre 0 y 10

Guardar el alumno como un **diccionario** y agregarlo a la lista.

---

### 3️⃣ Modificar Nota

* Buscar alumno **por nombre**
* Si existe:

  * Pedir nueva nota
  * Validar rango (0 a 10)
  * Actualizar solo la nota
* Si no existe:

  * Mostrar mensaje

---

### 4️⃣ Mostrar listado de alumnos

* Recorrer la lista
* Mostrar:

  * Nombre
  * Edad
  * Nota final
* Si la lista está vacía, avisar

---

### 5️⃣ Guardar y Salir

* Guardar los datos en `alumnos.json`
* Usar `json.dump()`
* Salir del programa

---

## ⚙️ Requerimientos Técnicos

✔ Lista de diccionarios
✔ Validación de rangos numéricos
✔ Manejo de excepciones con `try-except`
✔ Uso exclusivo de la librería `json`

---

## 🧩 Estructura Mental del Programa (CLAVE DE EXAMEN)

Piensa el ejercicio así:

1️⃣ Cargo el archivo JSON
2️⃣ Muestro el menú
3️⃣ Según la opción:

* Agrego
* Busco y modifico
* Muestro
* Guardo y salgo

Todo dentro de un `while True`

---

## 🧠 Chuleta de Examen (🔥 MUY IMPORTANTE)

### 📌 Para CARGAR JSON

* `try` → abrir y `json.load()`
* `except FileNotFoundError` → lista vacía

---

### 📌 Para AGREGAR

* Pido datos
* Valido con `if`
* Creo diccionario
* `append()` a la lista

---

### 📌 Para MODIFICAR (la más preguntada)

👉 Buscar → Recorrer → Comparar → Modificar → Avisar

Siempre:

* Usar `for`
* Usar una **bandera** (`encontrado = False`)
* Usar `break` cuando lo encuentres

---

### 📌 Para MOSTRAR

* Si lista vacía → mensaje
* Si no:

  * `for alumno in alumnos`

---

### 📌 Para GUARDAR

* `with open(..., 'w')`
* `json.dump(lista, archivo, indent=4)`
* `break`

---

## ❌ Errores Típicos que Bajan Nota

❌ Usar `and` en vez de `or` en validaciones
❌ No validar la nota
❌ No usar `break` al modificar
❌ Olvidar `append()`
❌ No manejar `FileNotFoundError`

---

## 🏆 Tip Final de Examen

Si te bloqueas:

> **Primero haz que el menú funcione**
> luego completas cada opción

El profe valora **la lógica**, incluso si falta algo pequeño.

---

🚀 **Si sabes hacer este ejercicio, sabes hacer el examen.**

Respira, confía en la lógica y escribe paso a paso 😎

---

# 🧱 Estructuras CLAVE que debes memorizar (FULL EXAMEN)

Esta sección es **oro puro**. Si memorizas estas estructuras, puedes resolver TODO el ejercicio aunque cambien el contexto.

---

## 📁 Estructura del archivo JSON (`alumnos.json`)

El archivo siempre es una **lista de diccionarios**:

```json
[
  {
    "nombre": "Juan",
    "edad": 20,
    "nota_final": 4.5
  },
  {
    "nombre": "Ana",
    "edad": 22,
    "nota_final": 3.8
  }
]
```

👉 Nunca es un solo diccionario
👉 Siempre es una lista `[]`

---

## 🔁 Estructura BASE del programa (OBLIGATORIA)

```python
import json

try:
    with open('alumnos.json', 'r') as archivo:
        alumnos = json.load(archivo)
except FileNotFoundError:
    alumnos = []
    print("Archivo no encontrado, se creó uno nuevo")

while True:
    print("MENÚ")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        pass
    elif opcion == "2":
        pass
    elif opcion == "3":
        pass
    elif opcion == "4":
        with open('alumnos.json', 'w') as archivo:
            json.dump(alumnos, archivo, indent=4)
        break
```

📌 Si esta estructura está bien → el ejercicio vale puntos.

---

## ➕ Estructura para AGREGAR un alumno

```python
nombre = input("Nombre: ")
edad = int(input("Edad: "))
nota = float(input("Nota final: "))

if edad < 0 or nota < 0 or nota > 10:
    print("Datos inválidos")
else:
    alumno = {
        "nombre": nombre,
        "edad": edad,
        "nota_final": nota
    }
    alumnos.append(alumno)
```

🧠 Clave:

* Validar con `or`
* Siempre usar `append()`

---

## ✏️ Estructura para MODIFICAR (LA MÁS IMPORTANTE)

```python
nombre_buscar = input("Nombre del alumno: ")
encontrado = False

for alumno in alumnos:
    if alumno["nombre"] == nombre_buscar:
        nueva_nota = float(input("Nueva nota: "))
        if nueva_nota < 0 or nueva_nota > 10:
            print("Nota inválida")
        else:
            alumno["nota_final"] = nueva_nota
            print("Nota actualizada")
            encontrado = True
        break

if not encontrado:
    print("Alumno no encontrado")
```

🧠 Memoriza esto:

> **Buscar → for → if → modificar → break → bandera**

---

## 📋 Estructura para MOSTRAR alumnos

```python
if not alumnos:
    print("No hay alumnos registrados")
else:
    for alumno in alumnos:
        print(alumno["nombre"], alumno["edad"], alumno["nota_final"])
```

---

## 💾 Estructura para GUARDAR

```python
with open('alumnos.json', 'w') as archivo:
    json.dump(alumnos, archivo, indent=4)
```

📌 `indent=4` casi siempre lo piden

---

## 🧠 Checklist mental antes de entregar

✔ Usé `try-except`
✔ Usé `while True`
✔ Usé lista de diccionarios
✔ Validé rangos
✔ Guardé con `json.dump`

---

## 🏁 Tip FINAL REAL DE EXAMEN

Si te bloqueas:

1️⃣ Escribe el `try-except`
2️⃣ Escribe el `while True`
3️⃣ Escribe el menú
4️⃣ Completa opción por opción

Eso **garantiza puntos**, incluso si no terminas todo.

---

💥 **Con estas estructuras puedes resolver los 5 ejercicios del examen.**
