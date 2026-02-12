estudiantes = []

def agregar_estudiante (nombre,nota):
    estudiante = {"nombre": nombre, "nota": nota}
    estudiantes.append(estudiante)


def mostrar_estudiantes():
    for e in estudiantes:
      print (e["nombre"], "-", e["nota"])


def calcular_promedio():
   suma = 0
   for e in estudiantes:
      suma = suma + e["nota"]
   promedio = suma / len(estudiantes)
   return promedio
                       

agregar_estudiante("alejandra", 4.5)
agregar_estudiante("guillermo", 3.8)
agregar_estudiante("carlos", 4.2)

mostrar_estudiantes()
print("promedio: ", calcular_promedio())