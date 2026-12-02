# =====================================================
# recursos.py - Cargar imágenes y sonidos en Pygame
# Academia Fibonacci - Python: de cero a aplicaciones reales
# =====================================================

import random                 # Para mover la moneda a un lugar al azar
import pygame                 # Biblioteca para crear juegos
from pathlib import Path      # Para manejar rutas de archivos en cualquier sistema

# --- 1. Iniciar Pygame y crear la ventana ---
pygame.init()                                  # Inicia todos los módulos de Pygame
pantalla = pygame.display.set_mode((800, 600)) # Ventana de 800 x 600 píxeles
pygame.display.set_caption("Cargando recursos")

# --- 2. Ruta de la carpeta de recursos ---
# __file__ es la ruta de este archivo .py
# .parent es la carpeta donde está guardado
# / "recursos" agrega la subcarpeta "recursos"
# Así el juego encuentra los archivos sin importar desde dónde se ejecute
CARPETA = Path(__file__).parent / "recursos"


# --- 3. Función para cargar imágenes ---
def cargar_imagen(nombre, tamanio=None):
    try:
        # Intenta abrir la imagen de la carpeta "recursos".
        # convert_alpha() la optimiza y conserva las partes transparentes
        imagen = pygame.image.load(CARPETA / nombre).convert_alpha()
    except (FileNotFoundError, pygame.error):
        # Si el archivo no existe o está dañado, el juego NO se cae:
        # se crea un cuadro magenta de respaldo para que se note que falta
        imagen = pygame.Surface((50, 50))
        imagen.fill((255, 0, 255))
    if tamanio:
        # Si se pidió un tamaño, se escala la imagen (ancho, alto)
        imagen = pygame.transform.scale(imagen, tamanio)
    return imagen


# --- 4. Función para cargar sonidos ---
def cargar_sonido(nombre):
    try:
        # Intenta cargar el sonido (.wav u .ogg)
        return pygame.mixer.Sound(CARPETA / nombre)
    except (FileNotFoundError, pygame.error):
        # Si falta el archivo o la computadora no tiene audio,
        # se devuelve None (nada) en lugar de detener el juego
        return None


# --- 5. Cargar los recursos del juego ---
nave = cargar_imagen("nave.png", (64, 64))
sonido_moneda = cargar_sonido("moneda.ogg")

# --- 6. Posición de la nave y de la moneda ---
# get_rect() crea un rectángulo del tamaño de la imagen;
# sirve para moverla y detectar choques
nave_rect = nave.get_rect(center=(400, 300))
moneda_rect = pygame.Rect(600, 150, 30, 30)   # x, y, ancho, alto
velocidad = 5
puntos = 0

fuente = pygame.font.SysFont(None, 36)        # Fuente para mostrar los puntos
reloj = pygame.time.Clock()                   # Controla los cuadros por segundo

# --- 7. Bucle principal del juego ---
corriendo = True
while corriendo:
    # 7.1 Revisar eventos (cerrar ventana, etc.)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # 7.2 Mover la nave con las flechas
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT] and nave_rect.left > 0:
        nave_rect.x -= velocidad
    if teclas[pygame.K_RIGHT] and nave_rect.right < 800:
        nave_rect.x += velocidad
    if teclas[pygame.K_UP] and nave_rect.top > 0:
        nave_rect.y -= velocidad
    if teclas[pygame.K_DOWN] and nave_rect.bottom < 600:
        nave_rect.y += velocidad

    # 7.3 ¿La nave tocó la moneda?
    if nave_rect.colliderect(moneda_rect):
        puntos += 1
        # Solo se reproduce si el sonido sí se cargó (no es None)
        if sonido_moneda:
            sonido_moneda.play()
        # La moneda aparece en otro lugar al azar
        moneda_rect.x = random.randint(0, 770)
        moneda_rect.y = random.randint(0, 570)

    # 7.4 Dibujar todo
    pantalla.fill((20, 20, 40))                              # Fondo azul oscuro
    pygame.draw.circle(pantalla, (255, 215, 0),
                       moneda_rect.center, 15)               # Moneda dorada
    pantalla.blit(nave, nave_rect)                           # Dibuja la nave
    texto = fuente.render("Monedas: " + str(puntos), True, (255, 255, 255))
    pantalla.blit(texto, (10, 10))

    pygame.display.flip()   # Muestra en pantalla lo que se dibujó
    reloj.tick(60)          # 60 cuadros por segundo

# --- 8. Cerrar Pygame ---
pygame.quit()