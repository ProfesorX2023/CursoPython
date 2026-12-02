# Revisa si el texto "luis_gerardo@correo" contiene "@"
# y si no contiene espacios. Combina ambas revisiones
# un and.

texto = "luis_gerardo@correo"
arroba = "@" in texto
espacio = " " in texto
print(espacio and arroba)