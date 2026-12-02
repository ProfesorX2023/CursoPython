# Pide un número entero positivo y calcula la suma de sus
# dígitos. Por ejemplo, 4721 da 4 + 7 + 2 + 1 = 14

numero = int(input("Número"))
suma = 0

while numero > 0:
    digito = numero % 10
    suma += digito
    numero //= 10

print(f"La suma de los dígitos es {suma}")
