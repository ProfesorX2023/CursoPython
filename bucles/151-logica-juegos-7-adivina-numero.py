'''
El clasico juego de adivinar el número. Guarda el número secreto en SECRETO = 47. El jugador tiene 7
intentos. En Cada vuelta pide un número y responde "Mas alto" o "Mas bajo". Si acierta, muestra
¡Ganaste en N intentos! y termina con break. Sis e acabn los intentos, muestra "Perdieste". El número
era 47 usando else del bucle
'''

SECRETO = 47
INTENTOS = 7

print("Adivina el número entre 1 y 100. tienes",INTENTOS,"intentos")

for intento in range(1, INTENTOS + 1):
    numero = int(input(f"Intento: {intento}/{INTENTOS}:"))

    if numero == SECRETO:
        print(f"¡Ganaste en {intento} intentos!")
        break
    elif numero < SECRETO:
        print("Mas alto")
    else:
        print("Mas bajo")
else:
    print(f"Perdiste. El númera era {SECRETO}")