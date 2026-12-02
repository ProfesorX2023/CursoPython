notas = [
    [80,75,90],
    [60,88,72],
    [95,91,99]
]

print(notas[1])
print(notas[1][2])
print(notas[2][0])

for fila in notas:
    print(f"Promedio: {sum(fila)/len(fila):.1f}")