mensaje = "Academia Fibonacci"
cifrado = ""

for letra in mensaje:
    if letra.isalpha():
        posicion = (ord(letra) - ord('a') + 3) % 26
        cifrado += chr(ord('a') + posicion)
    else:
        cifrado += letra

print(cifrado)