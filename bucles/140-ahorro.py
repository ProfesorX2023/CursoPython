'''
Una persona deposita Q. 500 cada mes en una cuenta que paga el
1% de interés mensual sobre el saldo. ¿Cuántos meses necesita
para llegar a Q10000?
'''

saldo = 0
meses = 0
META = 10000

while saldo < META:
    saldo += saldo *0.01
    saldo += 500
    meses += 1

print(f"Necesitas {meses} meses")
print(f"Saldo final: Q{saldo:,.2f}")