'''
    Una contraseña es segura si tiene al menos 8 caracteres, almenos una mayúscula, al menos un dígito y no
    tiene espacios. Muestra qué requisitos faltan
'''

clave = input("Contraseña: ")
tiene_mayus = False
tiene_digito = False

for c in clave:
    if c.isupper():
        tiene_mayus = True
    if c.isdigit():
        tiene_digito = True

faltan = []

if len(clave) <8:
    faltan.append("mínimo 8 caracteres")

if not tiene_mayus:
    faltan.append("una maúscula")
if not tiene_digito:
    faltan.append("una número")
if " " in clave:
    faltan.append("quita los espacios")

if faltan:
    print("Contraseña debil. Falta: " + ", ".join(faltan))
else:
    print("Contraseña segura")