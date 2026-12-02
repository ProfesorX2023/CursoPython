'''
El usuario tiene 3 intentos para escribir una contraseña. Si acierta
entra; si falla los 3 intentos, la cuenta se bloquea
'''

CLAVE = ("guate502")

for intento in range(1, 4):
    clave = input(f"Contraseña (intento {intento}/3): )")
    if clave == CLAVE:
        print("Acceso concedido")
        break
    print("Constraseña incorrecta")
else:
    print("Cuenta, bloqueada. Contacta al administrador")