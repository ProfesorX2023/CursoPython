'''
El mapa de juego mide 20 columnas (x de 0 a 19) por filas (y 0 a 9). el jugador está en x = 19,
y = 5. pide una dirección (w,a,s,d) y calcula la nueva posición con match. Si la nueva posición
queda fuera del mapa, no la cambies y mestra "¡Chocaste con la pared!". si queda dentro, muestra la nueva posicion
'''

x = 19
y = 5

direccion = input("Direccion (w,a,s,d):")

nuevo_x = x
nuevo_y = y

match direccion:
    case "w":
        nuevo_y = y - 1
    case "s":
        nuevo_y = y + 1
    case "a":
        nuevo_x = x - 1
    case "d":
        nuevo_x = x + 1
    case _:
        print("Dieccion no válida")

if 0 <= nuevo_x <= 19 and 0 <= nuevo_y <= 9:
    x = nuevo_x
    y = nuevo_y
    print(f"Nueva posición: x = {x}, y = {y}")
else:
    print("!Chocaste con la pared¡")
