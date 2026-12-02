for n in range(1,100):

    if n % 7 == 0 and n % 5 == 0:
        print(f"El primer múltiplo de 7 y 5 es {n}")
        break

    print(f"{n} no es")

for n in range(1, 100):

    if n % 3 == 0 and n % 5 == 0:
        print(f" múltiplo de 3 y 5 es {n}")
        continue

    print(f"{n} no es")
