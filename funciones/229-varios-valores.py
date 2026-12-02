def estadisticas(numeros):
    promedio = sum(numeros) / len(numeros)
    return min(numeros), max(numeros), promedio

notas = [78,92,65,88]
menor, mayor, prom = estadisticas(notas)
print(menor)
print(mayor)
print(prom) 