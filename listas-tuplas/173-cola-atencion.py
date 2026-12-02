'''
Simula la cola de un banco. El usuario escribe n para agregar a una
persona, a para atender y s para salir
La cola es una lista: se agrega al final con append y se atiende
desde el inicio con pop(0)
Antes de atender, revisa que la cola no este vacía
'''

cola = []

while True:
    print(f"Cola: {cola}")
    op = input("(n)uevo (a)tender (s)salir: ")
    if op == "n":
        cola.append(input("Nombre: "))
    elif op == "a":
        if cola:
            print(f"Atendiendo a {cola.pop(0)}")
        else:
            print("No hay nadie en la cola")
    elif op == "s":
        break