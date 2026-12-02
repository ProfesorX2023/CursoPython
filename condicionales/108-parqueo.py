# Un parqueo cobra Q10 la primera hora y Q7 cada hora adicional
# si el cliente tiene el ticket sellado de la tienda, la primera
# hora es grátis. Pídele las horas y si tiene ticket sellado
# Muestra el total

horas = int(input("Horas de parqueo: "))
ticket = input("¿Ticket sellado? (s/n): ") == "s"

if horas <= 0:
    print("Cantidad de horas inválida")
else:
    primera = 0 if ticket else 10
    adicionales = (horas - 1) * 7
    total = primera + adicionales
    print(f"Primera hora: Q{primera}")
    print(f"Horas adicionales ({horas - 1}): Q{adicionales}")
    print(f"Total a pagar: {total}")
