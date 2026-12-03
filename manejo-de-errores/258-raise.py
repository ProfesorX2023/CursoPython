def retirar(saldo, monto):
    if monto <= 0:
        raise ValueError("El monto debe ser positivo")
    if monto > saldo:
        raise ValueError("Fondos insuficientes: tienes Q{saldo}")
    return saldo - monto

saldo = 500
for monto in [200, -50, 900]:
    try:
        saldo = retirar(saldo, monto)
        print(f"Retiro de Q{monto} exitoso. Saldo: Q{saldo}")
    except ValueError as e:
        print(f"Retiro de Q{monto} rechazado: {e}")
