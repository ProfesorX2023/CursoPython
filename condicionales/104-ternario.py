edad = 16

if edad >= 18:
    estado = "adulto"
else:
    estado = "menor"

print(f"Estado: {estado}")

# forma corta

estado = "adulto" if edad >= 18 else "menor"
print(f"Estado: {estado}")

puntos = 8

print(f"Tienes: {puntos} punto{'s' if puntos != 1 else ''}")