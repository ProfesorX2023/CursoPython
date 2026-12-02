precios = {"cafe":15,"té":12,"chocolate":18}

try:
    producto = input("Ingrese el producto: ").lower()
    cantidad = int(input("Ingrese la cantidad del producto: "))
    precio_unitario = precios[producto]
    print(f"Total: {precio_unitario * cantidad}")
    print(f"Unidades por Q100: {100 // (precio_unitario * cantidad)}")
except ValueError:
    print("La cantidad debe ser un número entero")
except KeyError:
    print("Este producto no está en el menú")
except ZeroDivisionError:
    print("La cantidad no puede ser cero.")

