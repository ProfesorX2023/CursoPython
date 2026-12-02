alumnos = [
    {"nombre":"Sergio","nota":78},
    {"nombre":"Paola","nota":95},
    {"nombre":"Walter","nota":54},
]

alumnos.append({"nombre":"Lesly","nota":83})

print(alumnos)

for alumno in alumnos:
    estado = "Aprobado" if alumno["nota"] >= 60 else "Reprobado"
    print(f"{alumno['nombre']:<8} {alumno['nota']:>3} {estado}")

mejor = max(alumnos, key=lambda alumno: alumno["nota"])
print("Mejor nota:", mejor["nombre"])