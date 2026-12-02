'''
Una tienda tiene las ventanas de 3 vendedores en 4 semanas. Calcula
el total de cada vendedor y el total de cada semana.
Total por vendedor: sum(fila)
Total por semana: para cada columna c, suma ventas[f][c] de todas
las filas
'''

vendores = ["Elsa","Jorge","Iris"]

ventas = [
    [1200,950,1100,1300],
    [800,1150,900,1000],
    [1500,1400,1250,1600]
]

for nombre, fila in zip(vendores, ventas):
    print(f"{nombre:<6} total: Q{sum(fila):,}")

for c in range(4):
    total_semana = 0
    for f in range(len(ventas)):
        total_semana += ventas[f][c]
    print(f"Semana {c+1}: Q{total_semana:,}")