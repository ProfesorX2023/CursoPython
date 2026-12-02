# Pide el consumo de luz en kWh. Si es hasta 100, cada kWh
# cuesta Q 1.20; si pasa de los 100, los KWh extra cuesta Q1.80
# Muestra el total de la factura
PRECIO_BASE = 1.20
PRECIO_EXTRA = 1.80
LIMITE = 100

consumo = float(input("Ingresa tu consumo de luz en kWh"))

if consumo <= LIMITE:
    kwh_base =  consumo
    kwh_extra = 0
else:
    kwh_base = LIMITE
    kwh_extra = consumo - LIMITE

subtotal_base = kwh_base * PRECIO_BASE
subtotal_extra = kwh_extra * PRECIO_EXTRA
total = subtotal_base + subtotal_extra

print()
print("="*45)
print("\t\t\tFACTURA DE ENERGÍA ELÉCTRICA")
print(f"Consumo total:\t{consumo:>10.2f} kWh")
print("-"*45)
print(f"{'conceto':<18}{'kWh':>8}{'Precio':>9}{'Importe':>10}")
print("-"*45)
print(f"{'Hasta 100 kWh':<18}{kwh_base:>8.2f}{'Q ' +format(PRECIO_BASE, '.2F'):>9}{'Q ' + format(subtotal_base, '.2f'):>10}")
print(f"{'Excedebte':<18}{kwh_extra:>8.2f}{'Q ' + format(PRECIO_EXTRA, '.2f'):>9}{'Q ' + format(subtotal_extra, '.2f'):>10}")
print("-"*45)
print(f"{'TOTAL A PAGAR':<35}{'Q ' + format(total, '.2f'):>10}")
print("="*45)
print("\t\tGracias por su pago puntual")
print("="*45)