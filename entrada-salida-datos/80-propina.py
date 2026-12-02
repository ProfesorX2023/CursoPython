#Pide el total de la cuenta de un restaurante y el porcentaje
#de propina. Muestra la propina y el total a pagar con 2 decimales

cuenta =  float(input("Total de la cuenta: Q"))
porcentaje = int(input("Porcentaje de propina:"))

propina = cuenta * porcentaje / 100
total = cuenta + propina

print()
print(f"Cuenta: Q{cuenta:>15.2f}")
print(f"Propina: Q{propina:>15.2f} ({porcentaje}%)")
print(f"Total: Q{total:>15.2f}")