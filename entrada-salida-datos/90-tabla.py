# Pide el nombre y el precio de tres productos. Muestra una tabla
# Alineada con f-strings y el total al final

pro_1 = input("Ingrese el producto 1: ")
pre_1 = float(input("Ingrese el preco del producto 1: "))

pro_2 = input("Ingrese el producto 2: ")
pre_2 = float(input("Ingrese el preco del producto 2: "))

pro_3 = input("Ingrese el producto 3: ")
pre_3 = float(input("Ingrese el preco del producto 3: "))


print(f"{'Producto':<15}{'precio':<15}")
print(f"{pro_1:<15}Q. {pre_1:<15}")
print(f"{pro_2:<15}Q. {pre_2:<15}")
print(f"{pro_3:<15}Q. {pre_3:<15}")
print(f"{'precio':<15}Q. {pre_1+pre_2+pre_3:<15}")