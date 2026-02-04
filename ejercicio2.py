#Ejercicio 2: Sistema de Alumnos (Python)
#Contexto del Problema
#Una academia necesita registrar alumnos y sus notas finales usando un archivo JSON.
#Requerimientos Funcionales

import json


try:
    with open('alumnos.json') as archivo:
        alumnos = json.load(archivo)
except FileNotFoundError:
    alumnos = []
    print("Archivo no encontrado , se Creo un catalogo vacio.")

while True:
    print("\n--- SISTEMA DE ALUMNOS ---")
    print("1.Agregar Alumno")
    print("2.Modificar Nota Buscando al alumno por nombre")
    print("3.Mostrar listado de alumnos")
    print("4.Guardar y Salir")


    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        nombre = input("Ingrese el nombre del alumno: ")
        edad = int(input("Ingrese la edad del alumno: "))
        nota_final = float(input("Ingrese la nota final del alumno: "))
        
        if edad < 0 or nota_final < 0 or nota_final > 10:
            print("Error")
        else:
            alumno = {
                'nombre' : nombre,
                'edad' : edad,
                'nota_final' : nota_final
            }

            alumnos.append(alumno)
            print("Almuno agregado exitosamente...")

    elif opcion == "2":
        nombre_buscar = input("Ingrese el nombre del alumno: ")
        encontrado = False

        for alumno in alumnos:
            if alumno["nombre"] == nombre_buscar:
                nueva_nota = float(input("Ingrese la nueva nota (0 a 10): "))

                if nueva_nota < 0 or nueva_nota > 10:
                    print("Nota invalida")
                else:
                    alumno["nota_final"] = nueva_nota
                    print("Nota actualizada correctamente")
                    encontrado = True
                break

        if not encontrado:
            print("Alumno no encontrado")

    elif opcion == "3":
        print("\n--- LISTADO DE ESTUDIANTES ---")
        for alumno in alumnos:
            print(f"Nombre: {alumno['nombre']}")
            print(f"Edad: {alumno['edad']}")
            print(f"Nota_Final: {alumno['nota_final']}")

    elif opcion == "4":
        with open('alumnos.json', 'w') as archivo:
            json.dump(alumnos,archivo,indent=4)
            print("Cambios guardados correctamente")
            break
    else:
        print("Opcion invalidaaa")