import pygame
import sys

pygame.init()

ANCHO = 600
ALTO = 400
TAMANO_BLOQUE = 20

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego Snake - Version 1")


NEGRO = (20, 20, 20)
VERDE = (0, 200, 80)

posicion_x = ANCHO // 2
posicion_y = ALTO // 2

velocidad_x = TAMANO_BLOQUE
velocidad_y = 0

reloj = pygame.time.Clock()
FPS = 10

ejecutando = True

while ejecutando:

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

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

    posicion_x += velocidad_x
    posicion_y += velocidad_y

    pantalla.fill(NEGRO)

    pygame.draw.rect(
        pantalla,
        VERDE,
        (posicion_x, posicion_y, TAMANO_BLOQUE, TAMANO_BLOQUE)
    )

    pygame.display.update()

    reloj.tick(FPS)

pygame.quit()
sys.exit()