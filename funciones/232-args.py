def sumar(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total

print(sumar(1,2,3,4))
print(sumar(1,2,3,4,5,6,7))