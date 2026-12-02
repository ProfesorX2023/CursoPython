'''
    Escribe una funcion promedio(*notas) que acepte cualquier
    cantidad de notas.
'''

def promedio(*notas):
    total = 0
    return sum(notas) / len(notas)

print(promedio(80,80,96,75,20))