hay_reprobados = False
contador = 1
while contador <= 4:
    nota = int(input(f"Nota del alumno {contador}: "))
    if nota < 60:
        hay_reprobados = True
    contador += 1

if hay_reprobados:
    print("Hay alumnos en recuperación")
else:
    print("Todos aprobaron")