'''
    Organiza un juego de tablero en funciones. El jugador
    es un diccionario
    {"nombre": "...", "x": 0, "y":0, "vida":100, "ataque":10}
    Escribe las funciones
    mover_jugador(jugador, direccion, ancho, alto)
    cambia x o y según w/a/s/d sin salir de los límites.
    Devuelve True si se movió y False si chocón con la
    pared.
    mostrar_estado(jugador) muestra el nombre, posición
    y una barra de vida  hecha con caracteres ("#" *(vida//10))
    hay_colision(jugador, objeto) devuelve True si tienen
    la misma posición
    Une todo en main() con el bucle principal del juego
'''

def mover_jugador(jugador, direccion, ancho, alto):
    nuevo_x = jugador["x"]
    nuevo_y = jugador["y"]

    if direccion == "w":
        nuevo_y = nuevo_y - 1
    elif direccion == "s":
        nuevo_y = nuevo_y + 1
    elif direccion == "a":
        nuevo_x = nuevo_x - 1
    elif direccion == "d":
        nuevo_x = nuevo_x + 1
    else:
        return False

    if nuevo_x < 0 or nuevo_x >= ancho or nuevo_y < 0 or nuevo_y >= alto:
        return False

    jugador["x"] = nuevo_x
    jugador["y"] = nuevo_y

    return True

def mostrar_estado(jugador):
    barra = "❤️" * (jugador["vida"] // 10)
    print(jugador["nombre"], "| Posición: ", jugador["x"], jugador["y"])
    print("Vida:", barra, jugador["vida"])

def hay_colision(jugador, objeto):
    return jugador["x"] == objeto["x"] and jugador["y"] == objeto["y"]

def main():
    ancho = 8
    alto = 5
    nombre = input("Ingrese el nombre del jugador: ")
    jugador = {"nombre": nombre, "x":0, "y":0, "vida":100, "ataque":10}
    tesoro = {"nombre":"Tesoro", "x":5,"y":3}

    jugando = True
    while jugando:
        print()
        mostrar_estado(jugador)
        direccion = input("Mover (w/a/s/d) o q para salir").lower()

        if direccion == "q":
            print("Saliste del Juego")
            jugando = False
        else:
            se_movio = mover_jugador(jugador, direccion, ancho, alto)
            if not se_movio:
                print("Chochasete con la pared o la tecla no es váida")
            if hay_colision(jugador, tesoro):
                print("Encontraste el tesoro! Ganaste")
                jugando = False


main()