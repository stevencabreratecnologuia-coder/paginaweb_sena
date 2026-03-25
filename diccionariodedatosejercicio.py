# Registro de estudiantes
estudiantes = {
    "1001": {"nombre": "Juan", "edad": 16, "promedio": 4.2},
    "1002": {"nombre": "Laura", "edad": 17, "promedio": 4.8},
    "1003": {"nombre": "karen", "edad": 16, "promedio": 3.9},
    "1004": {"nombre": "tao", "edad": 15, "promedio": 4.5},
    "1005": {"nombre": "Andrés", "edad": 17, "promedio": 4.0},
    "1006": {"nombre": "diego", "edad": 16, "promedio": 4.7},
    "1007": {"nombre": "Daniel", "edad": 18, "promedio": 3.8},
    "1008": {"nombre": "Sofía", "edad": 15, "promedio": 4.6},
    "1009": {"nombre": "cano", "edad": 17, "promedio": 4.1},
    "1010": {"nombre": "cabrera", "edad": 16, "promedio": 4.9}
}

# MOSTRAR LISTADO GENERAL
print("\n--- REGISTRO GENERAL DE ESTUDIANTES ---")

for codigo in estudiantes:
    datos = estudiantes[codigo]
    print(f"\nCódigo del estudiante: {codigo}")
    print("Nombre del estudiante:", datos["nombre"])
    print("Edad del estudiante:", datos["edad"])
    print("Promedio del estudiante:", datos["promedio"])
# BUSCAR ESTUDIANTE
buscar = input("\nDigite el código del estudiante que desea consultar: ")

if buscar in estudiantes:
    print("\nInformación del estudiante:")
    datos = estudiantes[buscar]
    print("Nombre del estudiante:", datos["nombre"])
    print("Edad del estudiante:", datos["edad"])
    print("Promedio del estudiante:", datos["promedio"])
else:
    print("No se encontró el estudiante")

# REGISTRAR NUEVO ESTUDIANTE

nuevo = input("\nIngrese un código nuevo para el estudiante: ")

if nuevo not in estudiantes:
    nom = input("Nombre: ")
    ed = int(input("Edad: "))
    prom = float(input("Promedio: "))

    estudiantes[nuevo] = {
        "nombre": nom,
        "edad": ed,
        "promedio": prom
    }

    print("\nRegistro exitoso")
    print("Datos ingresados:")
    for dato in estudiantes[nuevo]:
        print(dato, ":", estudiantes[nuevo][dato])
else:
    print("El código ya está registrado")
# MODIFICAR PROMEDIO
actualizar = input("\nIngrese el código para modificar el promedio: ")

if actualizar in estudiantes:
    prom_nuevo = float(input("Nuevo promedio: "))
    estudiantes[actualizar]["promedio"] = prom_nuevo

    print("\nPromedio modificado correctamente")
    for clave in estudiantes[actualizar]:
        print(clave, ":", estudiantes[actualizar][clave])
else:
    print("No existe un estudiante con ese código")

# MOSTRAR RESULTADO FINAL
print("\n--- ESTADO FINAL DEL REGISTRO ---")
print(estudiantes)