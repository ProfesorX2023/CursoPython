#Un cliente paga Q100 por una compra de Q63. Calcula el vuelto y cuantos billetes
#de Q20, de Q10 y monedas de Q1 debe recibir, usando la menor cantidad posible
#Paso 1: el vuelto es 100 - 63 = 37
#Paso 2:Billetes de Q20 es 37 // 20 = 1. Lo que queda serían 37 % 20 = 17
#Paso 3: Billetes de Q10 es 17 // 10 = 1. Lo que queda es 17 % 10 = 7
#Paso 4: Monedas de Q1 es 7

pago = 100
compra = 63
vuelto = pago - compra

billetes_20 = vuelto // 20
vuelto %= 20
billetes_10 = vuelto // 10
vuelto %= 10
monedas_1 = vuelto

print("Vuelto total: Q", pago - compra)
print("Billetes de Q20", billetes_20)
print("Billetes de Q10", billetes_10)
print("Monedas de Q1 ", monedas_1)

