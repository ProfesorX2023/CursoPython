# Pide una altura y dibuja un triángulo centrad.
# Cada fila tiene menos espacios y más asteriscos
# que el anterior

altura = int(input("Digite la altura del triángulo: "))

for i in range(1,altura+1):
    espacios = " " * (altura-i)
    estrellas = "*" * (2*i - 1)
    print(espacios + estrellas)