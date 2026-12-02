'''
    Mejora el ahorcado: muestra las letras falladas en orden
    alfabético (", ".join(sorted(falladas))), avisa al jugador
    repite una letra sin contarla como error, dibuja
    el muñeco con una lista de 7 textos de varias líneas
    (uno por cada cantidad de errores, 0 a 6) mostrando
    dibujos[errores] en cada turno
'''

dibujos = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
]