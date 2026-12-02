nombre = "Rosa Chávez"
dpi = "2548963210101"
telefono = "4455-8899"
edad = 34
peso_kg = 62.5
estatura_m = 1.58
asegurado = True

imc = peso_kg / (estatura_m * estatura_m)

print("=" * 34)
print("FICHA DEL PACIENTE")
print("=" * 34)
print("Nombre:", nombre)
print("DPI:", dpi)
print("Telefono:", telefono)
print("Estatura:", estatura_m, "m")
print("edad:", edad, "años")
print("Peso:", peso_kg, "kg")
print("IMC", round(imc, 1))
print("Asegurado:", asegurado)