'''
    Crea un tablero. Representa un mapa de 5 filas por 8 columnas
    con una lista llena de ".". Guarda la posición del jugador
    en un tupla jugador = (2,3) (fila y columna) y la de tesoro
    en tesoro = (0,7). coloca "j" y "t" en el tablero y dibújalo con
    bucles anidados. despues pide movimientos (w/a/s/d) en while True.
    Calcula la nueva tupla, revisa que no salga del tablero, actualiza
    "j" y vuelve a dibujar. Cuando jugador == tesoro, muestra,
    "¡Encontraste el tosoro! y termina."
'''

# tablero.py - Mapa con jugador y tesoro

FILAS = 5
COLUMNAS = 8

# Sprites
VACIO = "🟩"
JUGADOR = "🧙"
TESORO = "💰"

# Crear el tablero lleno de pasto
tablero = []
for f in range(FILAS):
    fila = []
    for c in range(COLUMNAS):
        fila.append(VACIO)
    tablero.append(fila)

# Posiciones como tuplas (fila, columna)
jugador = (2, 3)
tesoro = (0, 7)

# Colocar al jugador y el tesoro
tablero[jugador[0]][jugador[1]] = JUGADOR
tablero[tesoro[0]][tesoro[1]] = TESORO

# Dibujar el tablero inicial
for f in range(FILAS):
    for c in range(COLUMNAS):
        print(tablero[f][c], end="")
    print()
print()

while True:
    mov = input("Movimiento (w/a/s/d): ").lower()

    fila, col = jugador

    if mov == "w":
        nueva = (fila - 1, col)
    elif mov == "s":
        nueva = (fila + 1, col)
    elif mov == "a":
        nueva = (fila, col - 1)
    elif mov == "d":
        nueva = (fila, col + 1)
    else:
        print("Usa solo w, a, s o d.")
        continue

    # Revisar que no salga del tablero
    if nueva[0] < 0 or nueva[0] >= FILAS or nueva[1] < 0 or nueva[1] >= COLUMNAS:
        print("No puedes salir del tablero.")
        continue

    # Borrar al jugador de su lugar anterior y moverlo
    tablero[fila][col] = VACIO
    jugador = nueva
    tablero[jugador[0]][jugador[1]] = JUGADOR

    # Volver a dibujar el tablero
    for f in range(FILAS):
        for c in range(COLUMNAS):
            print(tablero[f][c], end="")
        print()
    print()

    if jugador == tesoro:
        print("🎉 ¡Encontraste el tesoro! 🎉")
        break