print("1. Ver saldo")
print("2. Depositar")
print("3. Retirar")
opcion = input("Ingrese opcion: ")

match opcion:
    case "1":
        print("Tu saldo es de Q 1,250.00")
    case "2":
        print("Ingresa el monto a depositar")
    case "3":
        print("Ingresa el monto a retirar")
    case _:
        print("Opcion invalida")