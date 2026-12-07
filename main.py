import pygame
import sys
import random

# Inicializar Pygame
pygame.init()

# ---------------- CONFIGURACION ----------------
ANCHO = 600
ALTO = 400
TAMANO_BLOQUE = 20

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego Snake - Version 2")

# Colores
NEGRO = (20, 20, 20)
VERDE = (0, 200, 80)
VERDE_CLARO = (120, 230, 150)
ROJO = (220, 50, 50)
BLANCO = (255, 255, 255)

# Fuente para los textos
fuente = pygame.font.SysFont("Arial", 20)
fuente_grande = pygame.font.SysFont("Arial", 40)

# Control de velocidad
reloj = pygame.time.Clock()
FPS_INICIAL = 10


# ---------------- FUNCIONES ----------------
def cargar_record():
    # Lee el record guardado en el archivo. Si no existe, empieza en 0.
    try:
        archivo = open("record.txt", "r")
        valor = int(archivo.read())
        archivo.close()
        return valor
    except:
        return 0


def guardar_record(valor):
    # Guarda el record en el archivo
    archivo = open("record.txt", "w")
    archivo.write(str(valor))
    archivo.close()


def crear_comida(cuerpo, x, y):
    # Busca una posicion al azar que NO este sobre la serpiente
    while True:
        comida_x = random.randint(0, ANCHO // TAMANO_BLOQUE - 1) * TAMANO_BLOQUE
        comida_y = random.randint(0, ALTO // TAMANO_BLOQUE - 1) * TAMANO_BLOQUE
        if (comida_x, comida_y) not in cuerpo and (comida_x, comida_y) != (x, y):
            return (comida_x, comida_y)


def reiniciar():
    # Deja todo listo para una partida nueva
    x = ANCHO // 2
    y = ALTO // 2
    cuerpo = []                      # lista de posiciones del cuerpo
    comida = crear_comida(cuerpo, x, y)
    return x, y, TAMANO_BLOQUE, 0, cuerpo, comida


# ---------------- VARIABLES DEL JUEGO ----------------
posicion_x, posicion_y, velocidad_x, velocidad_y, cuerpo, comida = reiniciar()
largo = 3            # tamano de la serpiente
puntaje = 0
record = cargar_record()
FPS = FPS_INICIAL
pausa = False
terminado = False

# ---------------- BUCLE PRINCIPAL ----------------
ejecutando = True

while ejecutando:

    cambio_hecho = False   # solo se permite un cambio de direccion por cuadro

    # 1. Capturar eventos del usuario
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:
                ejecutando = False

            # Pausar o reanudar con la tecla P
            elif evento.key == pygame.K_p and not terminado:
                pausa = not pausa

            # Reiniciar con la tecla R cuando se perdio
            elif evento.key == pygame.K_r and terminado:
                posicion_x, posicion_y, velocidad_x, velocidad_y, cuerpo, comida = reiniciar()
                largo = 3
                puntaje = 0
                FPS = FPS_INICIAL
                terminado = False

            # Flechas: no se puede ir en sentido contrario al que se va
            elif not cambio_hecho and not pausa:

                if evento.key == pygame.K_UP and velocidad_y == 0:
                    velocidad_x = 0
                    velocidad_y = -TAMANO_BLOQUE
                    cambio_hecho = True

                elif evento.key == pygame.K_DOWN and velocidad_y == 0:
                    velocidad_x = 0
                    velocidad_y = TAMANO_BLOQUE
                    cambio_hecho = True

                elif evento.key == pygame.K_LEFT and velocidad_x == 0:
                    velocidad_x = -TAMANO_BLOQUE
                    velocidad_y = 0
                    cambio_hecho = True

                elif evento.key == pygame.K_RIGHT and velocidad_x == 0:
                    velocidad_x = TAMANO_BLOQUE
                    velocidad_y = 0
                    cambio_hecho = True

    # 2. Actualizar el juego (solo si no esta en pausa ni terminado)
    if not pausa and not terminado:

        # Guardar la posicion actual de la cabeza como parte del cuerpo
        cuerpo.insert(0, (posicion_x, posicion_y))

        # Mover la cabeza
        posicion_x += velocidad_x
        posicion_y += velocidad_y

        # Si el cuerpo es mas largo que "largo", se quita el ultimo bloque
        if len(cuerpo) > largo:
            cuerpo.pop()

        # Colision con los bordes
        if posicion_x < 0 or posicion_x >= ANCHO or posicion_y < 0 or posicion_y >= ALTO:
            terminado = True

        # Colision con su propio cuerpo
        if (posicion_x, posicion_y) in cuerpo:
            terminado = True

        # Comer la comida
        if (posicion_x, posicion_y) == comida:
            puntaje += 10
            largo += 1
            comida = crear_comida(cuerpo, posicion_x, posicion_y)

            # La velocidad aumenta cada 50 puntos (maximo 20)
            FPS = FPS_INICIAL + puntaje // 50
            if FPS > 20:
                FPS = 20

        # Actualizar el record
        if puntaje > record:
            record = puntaje

        # Si perdio, se guarda el record en el archivo
        if terminado:
            guardar_record(record)

    # 3. Dibujar
    pantalla.fill(NEGRO)

    # Comida
    pygame.draw.rect(pantalla, ROJO, (comida[0], comida[1], TAMANO_BLOQUE, TAMANO_BLOQUE))

    # Cuerpo de la serpiente
    for parte in cuerpo:
        pygame.draw.rect(pantalla, VERDE_CLARO, (parte[0], parte[1], TAMANO_BLOQUE, TAMANO_BLOQUE))

    # Cabeza de la serpiente
    pygame.draw.rect(pantalla, VERDE, (posicion_x, posicion_y, TAMANO_BLOQUE, TAMANO_BLOQUE))

    # Puntaje y record
    texto = fuente.render("Puntaje: " + str(puntaje) + "   Record: " + str(record), True, BLANCO)
    pantalla.blit(texto, (10, 5))

    # Mensajes
    if pausa:
        mensaje = fuente_grande.render("PAUSA", True, BLANCO)
        pantalla.blit(mensaje, (ANCHO // 2 - 60, ALTO // 2 - 25))

    if terminado:
        mensaje = fuente_grande.render("GAME OVER", True, ROJO)
        pantalla.blit(mensaje, (ANCHO // 2 - 105, ALTO // 2 - 45))
        ayuda = fuente.render("R = reiniciar   |   Esc = salir", True, BLANCO)
        pantalla.blit(ayuda, (ANCHO // 2 - 120, ALTO // 2 + 10))

    pygame.display.update()

    # 4. Controlar la velocidad del juego
    reloj.tick(FPS)

# Cerrar Pygame
pygame.quit()
sys.exit()