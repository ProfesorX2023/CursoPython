def pedir_notas(cantidad):
    notas = []
    for i in range(1,cantidad+1):
        notas.append(float(input(f"Nota {i}: ")))
    return notas

def promedio(notas):
    return sum(notas)/len(notas)

def estado(prom):
    return "APROBADO" if prom >= 60 else "REPROBADO"

def main():
    nombre = input("Alumno: ")
    notas = pedir_notas(3)
    prom = promedio(notas)
    print(f"{nombre}: {prom} - {estado(prom)}")

main()

# pedir_y_calcular