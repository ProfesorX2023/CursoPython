'''
 Crea una agenda con un menú para agregar un contacto(nombre y telefono)
 buscar un teléfono por nombre y listar todos los contactos
'''

agenda = {}

while True:
    op = input("\n1.Agregar 2.Buscar 3.Listar 4.Salir:")
    if op == "1":
        nombre = input("Nombre:").title()
        agenda[nombre] = input("Telefono:")
    elif op == "2":
        nombre = input("¿A quién buscas? ").title()
        print(agenda.get(nombre,"No está en la agenda"))
    elif op == "3":
        for nombre, tel in sorted(agenda.items()):
            print(f" {nombre:<15} {tel}")
    elif op == "4":
        break
    else:
        print("Opcion no valida")