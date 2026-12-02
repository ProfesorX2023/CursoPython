'''
    Escribe una función mayor_de_tres(a, b, c)
    sin usar max
'''

def mayor_de_tres(a, b, c):
    mayor = a
    if b > mayor:
        mayor = b
    if c > mayor:
        mayor = c
    return mayor

print(mayor_de_tres(4, 9, 2))
print(mayor_de_tres(7, 3, 7))
print(mayor_de_tres(-1, -5, -3))