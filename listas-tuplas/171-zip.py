productos = ["Cuaderno","Lápiz","Borrador"]
precios = [15.0,2.5,3.0]

for producto, precio in zip(productos, precios):
    print(f"{producto:<10} Q{precio:>6.2f}")