producto = {
    "codigo":"A15",
    "nombre":"Café molido",
    "precio":45.0
}

#Leer en un diccionario
print(producto["nombre"])
print(f"{producto['nombre']} cuesta Q{producto['precio']:.2f}")

#Leer sin errores

print(producto.get("nombre"))
print(producto.get("marca","sin marca"))
print(producto.get("existencia",0))

#Agregar y cambiar

producto["precio"] = 65.0
print(producto["precio"])
producto["existencia"] = 80
print(producto["existencia"])

print(producto)