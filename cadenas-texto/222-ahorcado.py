'''
    Crea el juego del ahorcado: guarda la palabra secretra en SECRETA = "quetzal". Muestra
    La palabra oculta con guiones bajos separados por espacios (_ _ _ _ _ _ _ ). En un bucle,
    pide una letra valida (con is alpha() y len == 1), conviertela en minúsculas. Guarda las
    letras adivinadas en un conjunto. Para mostrar el avance, construye el texto recorriendo
    SECRETA si la letra está en el conjunto, muestrala, si no, muestra. El jugador tiene 6
    errores. Gana cuando no quede ningún _
'''

SECRETA = "quetzal"
MAX_ERRORES = 6

adivinadas = set()
errores = 0

print("=== JUEGO DEL AHORCADO ===")
print("palabra: ", " ".join("_" for letra in SECRETA))
print(f"Tienes: {MAX_ERRORES} errores permitidos \n ")

while errores < MAX_ERRORES:
    letra = input("Ingrese una letra: ").strip()

    if not (letra.isalpha() and len(letra) == 1):
        print("Entrada no válida. Escribe UNA sola letra. \n")
        continue

    letra = letra.lower()

    if letra in adivinadas:
        print(f"Ya habías intentado la letra '{letra}'.\n")
        continue

    adivinadas.add(letra)

    if letra in SECRETA:
        print(print(f"¡Bien! La letra '{letra}' está en la palabra"))
    else:
        errores += 1
        print(f"La letra '{letra}' no está. Errores {errores}/{MAX_ERRORES}")

    avance = ""

    for c in SECRETA:
        if c in adivinadas:
            avance += c + " "
        else:
            avance += "_ "

    avance = avance.strip()

    print("Palabra: ",avance)
    print("Letras usadas: ", " ".join(sorted(adivinadas)), "\n")

    if "_" not in avance:
        print(f"¡Ganasete! la palabra secreta era '{SECRETA}'")
        break
else:
    print(f"Perdiste. La palabra secreta era '{SECRETA}'")