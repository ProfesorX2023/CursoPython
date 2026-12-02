'''
    Una frase es un palindromo si se lee igual al derecho
    y al revés, sin contar espacios ni mayusculas. Por
    Ejemplo, "Anita lava la tina"
'''

frase = input("Frase: ")
limpia = frase.lower().replace(" ", "")

if limpia == limpia[::-1]:
    print(f"{frase} es un palindromo")
else:
    print(f"{frase} no es un palindromo")