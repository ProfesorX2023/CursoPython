'''
    Escribe una función recursiva suma_digitos(n)
    y otra potencia(base,exp)
'''

#1256 o 59875, 10
def suma_digitos(n):
    if n < 10:
        return n
    return n % 10 + suma_digitos(n//10)

print(suma_digitos(8))
print(suma_digitos(10))
print(suma_digitos(1256))
print(suma_digitos(59875))

def potencia(base,exp):
    if exp == 0:
        return 1
    return base * potencia(base,exp-1)

print(potencia(2,5))