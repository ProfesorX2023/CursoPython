cuadrado = lambda x: x ** 2
print(cuadrado(7))

productos = [("Mouse",85),("Teclado",150),("USB",45)]
por_precio = sorted(productos, key=lambda x: x[1], reverse=True)
print(por_precio)

numeros = [3,8,15,22,31]
pares = list(filter(lambda n: n % 2 == 0, numeros))
print(pares)

dobles = list(map(lambda n: n * 2, numeros))
print(dobles)