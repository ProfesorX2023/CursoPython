precios = [45,12,89,3,27]
precios.sort()
print(precios)

precios.sort(reverse=True)
print(precios)

nombres = ["Zoila","ana","Bruno","carlos"]
print(sorted(nombres))
print(sorted(nombres, key=str.lower))
print(nombres)