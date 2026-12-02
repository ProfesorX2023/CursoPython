'''
Muestra las tablas de multiplicar del 1 al 5
completas utilizando bucles anidados
'''

for tabla in range(1,6):
    print(f"Tabla del {tabla} ")
    for multiplicador in range(1,11):
        print(f"{multiplicador} x {tabla} = {tabla * multiplicador}")
    print()