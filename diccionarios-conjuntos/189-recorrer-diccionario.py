notas = {"Matemática":80,"Ciencias":92,"Idioma":75}

print("Solo claves")
for materia in notas:
    print(" ",materia)

print("Solo notas")
for nota in notas.values():
    print(" ",nota)

print("Claves y valores")
for materia, nota in notas.items():
    print(f" {materia:<12} {nota} ")
