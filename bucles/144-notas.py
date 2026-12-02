'''
Pide las notas hasta que el usuario escriba -1. Muestra
cuentas notas se ingresaron, el promedio, la nota más alta
y la más baja
'''


suma = 0
alta = 0
baja = 101
contador = 0
nota = 0

nota = int(input("Ingrese la nota: "))

while nota != -1:

    suma += nota
    if nota > alta:
        alta = nota
    if nota < baja:
        baja = nota
    contador += 1
    nota = int(input("Ingrese la nota: "))

print(f"El número de notas es: {contador}")
print(f"El promedio es: {suma / contador}")
print(f"La nota mas alta es: {alta}")
print(f"La notas mas baja es: {baja}")