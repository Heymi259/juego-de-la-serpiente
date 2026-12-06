import pygame
import sys

# Inicializar Pygame
pygame.init()

# Configuracion de la ventana
ANCHO = 600
ALTO = 400
TAMANO_BLOQUE = 20

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego Snake - Version 1")

# Colores
NEGRO = (20, 20, 20)
VERDE = (0, 200, 80)

# Posicion inicial de la serpiente
posicion_x = ANCHO // 2
posicion_y = ALTO // 2

# Direccion inicial: hacia la derecha
velocidad_x = TAMANO_BLOQUE
velocidad_y = 0

# Control de velocidad
reloj = pygame.time.Clock()
FPS = 10

# Bucle principal del videojuego
ejecutando = True

while ejecutando:

    # Capturar eventos del usuario
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

        # Controlar el movimiento con las flechas
        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_UP:
                velocidad_x = 0
                velocidad_y = -TAMANO_BLOQUE

            elif evento.key == pygame.K_DOWN:
                velocidad_x = 0
                velocidad_y = TAMANO_BLOQUE

            elif evento.key == pygame.K_LEFT:
                velocidad_x = -TAMANO_BLOQUE
                velocidad_y = 0

            elif evento.key == pygame.K_RIGHT:
                velocidad_x = TAMANO_BLOQUE
                velocidad_y = 0

    # Actualizar la posicion de la serpiente
    posicion_x += velocidad_x
    posicion_y += velocidad_y

    # Dibujar el fondo
    pantalla.fill(NEGRO)

    # Dibujar la serpiente
    pygame.draw.rect(
        pantalla,
        VERDE,
        (posicion_x, posicion_y, TAMANO_BLOQUE, TAMANO_BLOQUE)
    )

    # Actualizar la pantalla
    pygame.display.update()

    # Controlar la velocidad del juego
    reloj.tick(FPS)

# Cerrar Pygame
pygame.quit()
sys.exit()