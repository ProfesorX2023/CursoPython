'''
Calcula suma de todos los números del 1 al 1000 con un bucle,
compara con la fórmula n * (n + 1) / 2
'''

acumulado = 0
for n in range(1, 1001):
    acumulado += n

print(f"La suma de 1 hasta 1000 es: {acumulado}")
print(f"Utilizando la fórmula tenemos: { n * (n + 1) / 2}")