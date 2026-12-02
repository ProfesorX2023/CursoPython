frutas = ["mango","piña","papaya"]

print(" ".join(frutas))
print(", ".join(frutas))
print(" - ".join(frutas))

letras = list("python")
print(letras)
print("".join(letras))

numeros = [1,2,3]
print("+".join(str(n) for n in numeros), "=", sum(numeros))