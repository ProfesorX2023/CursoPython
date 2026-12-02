'''
    Pide un correo y valida que tenga exactamente una @,
    al menos un puntes despúes de la @ y ningún espacio
'''

correo = input("Ingrese su correo")

valido = True

if correo.count("@") != 1:
    valido = False
else:
    dominio = correo.split("@")[1]
    if "." not in dominio:
        print("Error: debe haber al menos un punto desúes de la @")
        valido = False

if " " in correo:
    print("Error: el correo no debe tener espacios")
    valido = False

if valido:
    print("Correo valido:", correo)