saldo = 1000

while True:
    print(f"\nSaldo: Q{saldo}")
    print("1. Retirar 2. Depositar 3. Salir")
    opcion = input("Opción: ")

    if opcion == "1":
        monto = int(input("Monto a retirar: "))
        if monto <= saldo:
            saldo -= monto
        else:
            print("Fondos insuficientes")
    elif opcion == "2":
        saldo += int(input("Monto a depositar: "))
    elif opcion == "3":
        print("Gracias por usar el cajero")
        break
    else:
        print("Opción inválida")