mensaje = "Soy global"

def funcion():
    interna = "Soy local"
    print(interna)
    print(mensaje)

funcion()
print(mensaje)
#print(interna)