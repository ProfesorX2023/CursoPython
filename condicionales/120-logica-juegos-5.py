'''
Pide al susuario las vidas jugador, su puntaje y si tiene la llave(s/n). Decide el estado de la partida:
si las vidas son 0 o menos, muestra "GAME OVER", si el puntaje es 1000 o más y tiene la llave, muestra
"¡GANASTE!", si el puntaje es 1000 o meás pero no tiene la llave, muestra "Busca la llave para
abrir la puerta", en cualquier otro caso muestra "Sigue jugando". Cuida el orden de las condiciones
'''

vidas = int(input("Ingresa las vidas del jugador:"))