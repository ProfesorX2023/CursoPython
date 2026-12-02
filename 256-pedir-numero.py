while True:
    try:
        precio = float(input("Ingrese el precio: "))
        break
    except ValueError:
        print("Ingrese un numero válido, Ejemplo 25.50")

print(f"Precio con IVA: Q{precio * 1.12:.2f}")