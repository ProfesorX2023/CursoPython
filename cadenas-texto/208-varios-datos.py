a,b,c = input("Escribe tres números separados por espacio: ").split()
suma = int(a)+int(b)+int(c)
print("Suma:",suma)

numeros = [float(x) for x in input("Notas: ").strip().split(",")]
print("Promedio:",sum(numeros)/len(numeros))