nota = int(input("Nota: (0-100)"))

while nota < 0 or nota > 100:
    print("Nota fuera de rango, intenta de nuevo")
    nota = int(input("Nota: (0-100)"))

print(f"Nota registrada: {nota}")