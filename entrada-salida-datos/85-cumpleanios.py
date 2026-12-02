# Pide al usuario su nombre y su año de nacimiento. metra cuantos
# años cumple en 2026 con una f-string

nombre = input("Ingrese su nombre: ")
anio = int(input("Ingrese su año de nacimiento: "))

cumple = 2026 - anio
print(f"{nombre} tu edad es: {cumple}")