notas = {"Matemática":80,"Ciencias":92,"Idioma":75,"Sociales":81}

promedio = sum(notas.values()) / len(notas)
mejor = max(notas, key=notas.get)
peor = min(notas, key=notas.get)

print(f"Promedio: {promedio:.2f}")
print(f"Mejor materia: {mejor} ({notas[mejor]})")
print(f"Mejor a reforzar: {peor} ({notas[peor]})")