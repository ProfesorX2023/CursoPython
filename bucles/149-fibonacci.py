'''
Muestra los primeros 15 números de la sucesión de Fibonacci:
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, ...
Cada número es la suma de sus anteriores
'''

a = 0
b = 1
for n in range(1,15):
    print(a, end = ", ")
    a , b = b,  a + b