carrito = {"arroz":2,"frijol":3,"azucar":1,"cafe":1}

del carrito["azucar"]
print(carrito)

cantidad = carrito.pop("frijol")
print("se quitó frijol, había: ",cantidad)
print(carrito)

print(carrito.pop("aceite","no estaba"))

carrito.clear()
print(carrito)