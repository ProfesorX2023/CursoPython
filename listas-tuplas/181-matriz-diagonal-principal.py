'''
Crea una matriz de 3x3 con números y muestra la suma de la diagonal
principal (m[0][0] + m[1][1] + m[2][2]), calculada con bucle
'''

m = [
    [4,7,2],
    [1,5,9],
    [8,3,6]
]

print("Matriz")
for fila in m:
    print(fila)

suma = 0
for i in range(len(m)):
    suma += m[i][i]

print("Suma de la diagonal principal:",suma)