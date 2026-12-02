original = [1,2,3]
otro_nombre = original
otro_nombre.append(4)
print("original: ", original)
print("otro_nombre: ", otro_nombre)

copia = original.copy()
copia.append(5)
print("copia: ", copia)