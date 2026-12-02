# Pide la base y la altura de un triángulo. Calcula el área con dos decimales

base = float(input("Ingrese la base: "))
altura = float(input("Ingrese la altura: "))

area = base * altura / 2

print(f"El área del triángulo es: {round(area,2)} cm²")