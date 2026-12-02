numeros = [1,2,3,4,5,6]

cuadrados = [n ** 2 for n in numeros]
pares = [n for n in numeros if n % 2 == 0]
precios_con_iva = [round(p * 1.12,2) for p in [10,25.5,100]]

print(cuadrados)
print(pares)
print(precios_con_iva)