notas = []
for i in range(1,4):
    nota = int(input(f"Notas {i}: "))
    notas.append(nota)

print("Notas: ", notas)

aprobadas = []
for n in notas:
    if n >= 60:
        aprobadas.append(n)

print(f"Aprobadas: {aprobadas}")