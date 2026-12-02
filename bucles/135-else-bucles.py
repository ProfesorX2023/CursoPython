n = int(input("Introduce un numero: "))

for divisor in range(2,n):
    if n % divisor == 0:
        print(f"{n} no es primo, se divide entre {divisor}")
        break
else:
    print(f"{n} primo")
