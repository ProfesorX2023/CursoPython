'''
    Escribe area_rectagulo(base, altura) y area_circulo(radio)
    con return. Úsalas para calcular el área de un terreno
    con ambas formas
'''

def area_rectangulo(base, altura):
    return base * altura

def area_circulo(radio):
    return 3.1416 * radio ** 2


area = area_rectangulo(5, 10)
area2 = area_circulo(6)

print(f"Area rectangulo: {area} m²")
print(f"Area círculo: {area2} m²")