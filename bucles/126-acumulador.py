total = 0
cantidad = 0

precio = float(input("Precio o (0 para terminar): "))
while precio != 0:
    total += precio
    cantidad += 1
    precio = float(input("Precio o (0 para terminar): "))

print(f"Productos: {cantidad}")
print(f"Total: Q.{total:.2f}")

if cantidad > 0:
    print(f"Promedio: Q{total/cantidad:.2f}")

