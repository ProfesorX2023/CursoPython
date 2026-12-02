'''
Invierte una lista de 6 elementos de tres formas: con reverse(),
con [::-1] y con un bucle que construya una nueva lista
'''

original = [5,8,9,4,3,1,]
copia = original[:]
copia.reverse()
print(copia)
print(original[::-1])
vacia = []
for numero in original:
    vacia.insert(0,numero)

print(vacia)