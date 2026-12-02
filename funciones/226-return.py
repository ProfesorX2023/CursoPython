def calcular_iva(precio):
    return precio * 0.12

def precio_final(precio):
    return precio + calcular_iva(precio)

iva = calcular_iva(250)
print(f"IVA: Q{iva:.2f}")
print(f"FINAL: Q{precio_final(250):.2f}")