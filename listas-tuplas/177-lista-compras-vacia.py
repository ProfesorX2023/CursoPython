'''
Crea una lista de compras vacia. Con un menú, permite agregar productos,
elminar un producto y mostrar la lsita ordenadamente
'''

compras = []

while True:
    opcion = input("Ingrse una opcion: (a)gregar (e)liminar (m)mostrar")
    if opcion == "a":
        articulo = input("Ingrese articulo: ")
        compras.append(articulo)
        print(compras)
    elif opcion == "e":
        if len(compras) == 0:
            print("No hay articulos para elminar")
            continue
        compras.pop()
        print(compras)
    elif opcion == "m":
        print("Mostrando productos")
        print(compras)