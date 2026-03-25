# Diccionario de estudiantes
estudiantes = {
    "1001": {"nombre": "Juan", "edad": 16, "promedio": 4.2},
    "1002": {"nombre": "Laura", "edad": 17, "promedio": 4.8},
    "1003": {"nombre": "Carlos", "edad": 16, "promedio": 3.9},
    "1004": {"nombre": "María", "edad": 15, "promedio": 4.5},
    "1005": {"nombre": "Andrés", "edad": 17, "promedio": 4.0},
    "1006": {"nombre": "Valentina", "edad": 16, "promedio": 4.7},
    "1007": {"nombre": "Daniel", "edad": 18, "promedio": 3.8},
    "1008": {"nombre": "Sofía", "edad": 15, "promedio": 4.6},
    "1009": {"nombre": "Mateo", "edad": 17, "promedio": 4.1},
    "1010": {"nombre": "Camila", "edad": 16, "promedio": 4.9}
}


# MOSTRAR TODOS

print("\nLISTA DE ESTUDIANTES")
for codigo, datos in estudiantes.items():
    print("Código:", codigo)
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")
    print("-" * 30)


# CONSULTAR POR CÓDIGO

codigo_buscar = input("\nIngrese el código a buscar del estudiante: ")
estudiante = estudiantes.get(codigo_buscar)

if estudiante:
    print("\nESTUDIANTE ENCONTRADO")
    for clave, valor in estudiante.items():
        print(f"{clave}: {valor}")
else:
    print("El estudiante no existe")


# AGREGAR NUEVO ESTUDIANTE

codigo_nuevo = input("\nIngrese el nuevo código: ")

if codigo_nuevo in estudiantes:
    print("Ese código ya existe")
else:
    nombre = input("Ingrese el nombre del estudiante: ")
    edad = int(input("Ingrese la edad del estudiante: "))
    promedio = float(input("Ingrese el promedio del estudiante: "))

    estudiantes[codigo_nuevo] = {
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    }

    print("\nEstudiante agregado correctamente")
    print("Datos del nuevo estudiante:")
    for clave, valor in estudiantes[codigo_nuevo].items():
        print(f"{clave}: {valor}")


# ACTUALIZAR PROMEDIO

codigo_actualizar = input("\nIngrese el código para actualizar promedio: ")

if codigo_actualizar in estudiantes:
    nuevo_promedio = float(input("Ingrese el nuevo promedio: "))
    estudiantes[codigo_actualizar]["promedio"] = nuevo_promedio

    print("\nPromedio actualizado correctamente")
    print("Datos actualizados:")
    for clave, valor in estudiantes[codigo_actualizar].items():
        print(f"{clave}: {valor}")
else:
    print("El código no existe")
# MOSTRAR DICCIONARIO FINAL

print("\nDICCIONARIO FINAL")
print(estudiantes)