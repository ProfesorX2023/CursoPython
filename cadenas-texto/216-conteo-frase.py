'''
    Pide una frase y muestra cuantas vocales, consonantes y espacios tiene
'''

frase = input("Ingrese una frase: ")

vocales = "aeiouáéíóú"
vocales_conteo = 0
consonantes_conteo = 0
espacios_conteo = 0

for letra in frase.lower():
    if letra in vocales:
        vocales_conteo += 1
    elif letra.isalpha():
        consonantes_conteo += 1
    elif letra == " ":
        espacios_conteo += 1

print("Vocales: ",vocales_conteo)
print("Consonantes: ",consonantes_conteo)
print("Espacios: ",espacios_conteo)
