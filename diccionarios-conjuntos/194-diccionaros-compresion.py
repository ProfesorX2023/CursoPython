precios = {"pan":1.0,"leche":12.0,"huevos":22.0}

con_iva = {prod: round(p*1.12,2) for prod,p in precios.items()}
caros = {prod: p for prod, p in precios.items() if p > 10}
cuadrados = {n: n ** 2 for n in range(1,6)}

print(con_iva)
print(caros)
print(cuadrados)