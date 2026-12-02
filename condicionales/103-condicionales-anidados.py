usuario = input("Usuario: ")
clave = input("Clave: ")

if usuario == "admin":
    if clave == "fibon2026":
        print("Bienvenido, administrador")
    else:
        print("Clave incorrecta")
else:
    print("Usuario incorrecta")

