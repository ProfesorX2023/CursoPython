def clasificar_nota(nota):
    if nota < 0 or nota > 100:
        return "Nota invalida"
    if nota >= 90:
        return "Excelente"
    if nota >= 60:
        return "Aprobado"
    return "Reprobado"

for nota in [95, 74, 40, 120]:
    print(nota, "->", clasificar_nota(nota))