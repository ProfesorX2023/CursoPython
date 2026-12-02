puntos = 0

def gana_puntos_mal():
    puntos = 10

def gana_puntos():
    global puntos
    puntos += 10


gana_puntos_mal()
print(puntos)
gana_puntos()
print(puntos)