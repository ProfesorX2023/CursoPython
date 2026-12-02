'''
Muestra los números del 1 al 50 que son mútiplos de 3, en una sola linea
'''

for n in range(1, 51):
    if n % 3 == 0:
        print(n,end=", ")