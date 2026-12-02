'''
Crea el bucle principal de un juego por turnos. El héroe tiene
50 de vida y acata con 8; el mounstro tiene 40 de vida y ataca
con 6. Usa while mientras ambos sigan vivos. En cada turno
pregunta al jugador: a para atacar o c para curarse (+10 devida,
maximo 50). Después del turno del heroe, si el mounstro sigue vivo,
contraatca. muestra la vida de ambos en cada turno y, al salir
del bucle quien ganó
'''

VIDA_MAX = 50

vida_heroe = 50
ataque_heroe = 8
vida_mounstro = 40
ataque_mounstro = 6

turno = 1

while vida_heroe > 0 and vida_mounstro > 0:
    print(f"\n--- Turno {turno} ---")
    print(f"Heroes: {vida_heroe} HP | Mounstro: {vida_mounstro} HP")

    accion = input("¿Qué haces? (a = atacar, c = curarse): ").lower()

    if accion == "a":
        vida_mounstro -= ataque_heroe
        print(f"Atacas al mounstro y le quistas {ataque_heroe} de vida.")
    elif accion == "c":
        vida_heroe += 10
        print("Te curas 10 de vida. (máximo 50.)")
    else:
        print("Opción no válida. Escribe 'a' o 'c'")
        continue

    if vida_mounstro > 0:
        vida_heroe -= ataque_mounstro
        print(f"El mounstro contraataca y te quita {ataque_mounstro} de vida")

    turno += 1

if vida_heroe < 0:
    vida_heroe = 0
if vida_mounstro < 0:
    vida_mounstro = 0

print("\n=== Fin del combate ===")
print(f"Heroe: {vida_heroe} HP | Mounstro: {vida_mounstro} HP")

if vida_heroe > 0:
    print("¡Ganó! el héroe")
else:
    print("¡Ganó! el mounstro")
