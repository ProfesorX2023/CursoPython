# Muestra un menú de inicio con un marco centrado usando :^ pide al
# jugador su nombre y la dificultad (1, 2 o 3) con int(input().
# Calcula las vidias iniciales como 6 - dificultad y el multiplicador
# como dificultad * 1.5. Muestra con f-string un mensaje de
# bienvenida, Ana. Dificultad 2: Empliezas con 4 vidas y canas x3.0
# puntos

nombre = input("Ingresa tu nombre: ")
dificultad = int(input("Ingresa tu dificultad (1,2 o 3): "))
vidas = "❤️❤️❤️❤️" + "❤️"*(3 - dificultad)
puntos = dificultad * 1.5

ancho = 34
print("="*ancho)
print(f"{'LA AVENTURA MAYA':^{ancho}}")
print("="*ancho)
print(f"{'Nombre:':<12}{nombre:<12}")
print(f"{'dificultad':<12}{dificultad:<12}")
print(f"{'vidas':<12}{vidas:12}")
print(f"{'puntos':<12}{puntos:<12}")