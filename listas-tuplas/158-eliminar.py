fila = ["Ana","Luis","Marta","Pedro","Sofía"]

fila.remove("Marta")
print(fila)

atendido = fila.pop(0)
print("Atendido: ", atendido)
print(fila)

ultimo = fila.pop()
print("Se retiró:", ultimo)
print(fila)

del fila[0]
print(fila)