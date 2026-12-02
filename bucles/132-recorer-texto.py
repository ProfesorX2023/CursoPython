palabra = "Python"
for letra in palabra:
    print(letra)

frase = "programar en python es divertido"
vocales = 0
for letra in frase:
    if letra in "aeiou":
        vocales += 1
print(f"La frase tiene {vocales} vocales")