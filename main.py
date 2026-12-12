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
pygame.display.set_caption("Juego Snake - Proyecto Integrador")

# Colores
NEGRO = (20, 20, 20)
VERDE = (0, 200, 80)
VERDE_CLARO = (120, 230, 150)
ROJO = (220, 50, 50)
BLANCO = (255, 255, 255)
GRIS = (150, 150, 150)
AMARILLO = (250, 220, 60)
GRIS_OBSTACULO = (110, 110, 120)
GRIS_BORDE = (60, 60, 70)

# Fuentes
fuente = pygame.font.SysFont("Arial", 20)
fuente_media = pygame.font.SysFont("Arial", 28)
fuente_grande = pygame.font.SysFont("Arial", 48)

# Control de velocidad
reloj = pygame.time.Clock()

# Niveles de dificultad: (nombre, velocidad inicial en FPS, cantidad de obstaculos)
NIVELES = [("Facil", 7, 2), ("Normal", 10, 5), ("Dificil", 14, 8)]

# Opciones del menu principal
OPCIONES_MENU = ["Jugar", "Salir"]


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


def crear_comida(cuerpo, x, y, obstaculos):
    # Busca una posicion al azar que NO este sobre la serpiente ni sobre un obstaculo
    while True:
        comida_x = random.randint(0, ANCHO // TAMANO_BLOQUE - 1) * TAMANO_BLOQUE
        comida_y = random.randint(0, ALTO // TAMANO_BLOQUE - 1) * TAMANO_BLOQUE
        if (comida_x, comida_y) not in cuerpo and (comida_x, comida_y) != (x, y) and (comida_x, comida_y) not in obstaculos:
            return (comida_x, comida_y)


def crear_obstaculos(cantidad):
    # Crea una lista de obstaculos en posiciones al azar.
    # La fila del centro queda libre para que la serpiente pueda arrancar sin chocar.
    obstaculos = []
    while len(obstaculos) < cantidad:
        obstaculo_x = random.randint(0, ANCHO // TAMANO_BLOQUE - 1) * TAMANO_BLOQUE
        obstaculo_y = random.randint(0, ALTO // TAMANO_BLOQUE - 1) * TAMANO_BLOQUE
        if obstaculo_y != ALTO // 2 and (obstaculo_x, obstaculo_y) not in obstaculos:
            obstaculos.append((obstaculo_x, obstaculo_y))
    return obstaculos


def partida_nueva(cantidad_obstaculos):
    # Deja todas las variables de la partida listas para empezar de cero
    x = ANCHO // 2
    y = ALTO // 2
    cuerpo = []
    obstaculos = crear_obstaculos(cantidad_obstaculos)
    comida = crear_comida(cuerpo, x, y, obstaculos)
    largo = 3
    puntaje = 0
    pausa = False
    terminado = False
    return x, y, TAMANO_BLOQUE, 0, cuerpo, comida, obstaculos, largo, puntaje, pausa, terminado


def dibujar_texto(texto, tipo_fuente, color, y):
    # Dibuja un texto centrado horizontalmente en la altura "y"
    imagen = tipo_fuente.render(texto, True, color)
    x = ANCHO // 2 - imagen.get_width() // 2
    pantalla.blit(imagen, (x, y))


# ---------------- VARIABLES DEL JUEGO ----------------
estado = "menu"            # pantalla actual: menu, nombre, dificultad o juego
opcion_menu = 0            # opcion seleccionada en el menu
opcion_nivel = 1           # nivel seleccionado (empieza en Normal)
nombre = ""                # nombre del jugador
FPS_BASE = 10              # velocidad inicial segun la dificultad
FPS = FPS_BASE

posicion_x, posicion_y, velocidad_x, velocidad_y, cuerpo, comida, obstaculos, largo, puntaje, pausa, terminado = partida_nueva(0)
record = cargar_record()

# ---------------- BUCLE PRINCIPAL ----------------
ejecutando = True

while ejecutando:

    cambio_hecho = False   # solo se permite un cambio de direccion por cuadro

    # 1. Capturar eventos del usuario
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.KEYDOWN:

            # ----- Pantalla: MENU -----
            if estado == "menu":
                if evento.key == pygame.K_UP:
                    opcion_menu = (opcion_menu - 1) % len(OPCIONES_MENU)
                elif evento.key == pygame.K_DOWN:
                    opcion_menu = (opcion_menu + 1) % len(OPCIONES_MENU)
                elif evento.key == pygame.K_RETURN:
                    if opcion_menu == 0:
                        estado = "nombre"
                    else:
                        ejecutando = False
                elif evento.key == pygame.K_ESCAPE:
                    ejecutando = False

            # ----- Pantalla: NOMBRE DEL JUGADOR -----
            elif estado == "nombre":
                if evento.key == pygame.K_RETURN:
                    if len(nombre) > 0:          # el nombre no puede estar vacio
                        estado = "dificultad"
                elif evento.key == pygame.K_BACKSPACE:
                    nombre = nombre[:-1]
                elif evento.key == pygame.K_ESCAPE:
                    estado = "menu"
                else:
                    # Se aceptan letras, numeros y espacios (maximo 12 caracteres)
                    letra = evento.unicode
                    if (letra.isalnum() or letra == " ") and len(nombre) < 12:
                        nombre += letra

            # ----- Pantalla: DIFICULTAD -----
            elif estado == "dificultad":
                if evento.key == pygame.K_UP:
                    opcion_nivel = (opcion_nivel - 1) % len(NIVELES)
                elif evento.key == pygame.K_DOWN:
                    opcion_nivel = (opcion_nivel + 1) % len(NIVELES)
                elif evento.key == pygame.K_RETURN:
                    FPS_BASE = NIVELES[opcion_nivel][1]
                    FPS = FPS_BASE
                    posicion_x, posicion_y, velocidad_x, velocidad_y, cuerpo, comida, obstaculos, largo, puntaje, pausa, terminado = partida_nueva(NIVELES[opcion_nivel][2])
                    estado = "juego"
                elif evento.key == pygame.K_ESCAPE:
                    estado = "nombre"

            # ----- Pantalla: JUEGO -----
            elif estado == "juego":

                if evento.key == pygame.K_ESCAPE:
                    estado = "menu"

                # Pausar o reanudar con la tecla P
                elif evento.key == pygame.K_p and not terminado:
                    pausa = not pausa

                # Reiniciar con la tecla R cuando se perdio
                elif evento.key == pygame.K_r and terminado:
                    FPS = FPS_BASE
                    posicion_x, posicion_y, velocidad_x, velocidad_y, cuerpo, comida, obstaculos, largo, puntaje, pausa, terminado = partida_nueva(NIVELES[opcion_nivel][2])

                # Volver al menu con la tecla M cuando se perdio
                elif evento.key == pygame.K_m and terminado:
                    estado = "menu"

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

    # 2. Actualizar el juego (solo en la pantalla de juego)
    if estado == "juego" and not pausa and not terminado:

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

        # Colision con un obstaculo
        if (posicion_x, posicion_y) in obstaculos:
            terminado = True

        # Comer la comida
        if (posicion_x, posicion_y) == comida:
            puntaje += 10
            largo += 1
            comida = crear_comida(cuerpo, posicion_x, posicion_y, obstaculos)

            # La velocidad aumenta cada 50 puntos (maximo 10 FPS mas que la inicial)
            FPS = FPS_BASE + puntaje // 50
            if FPS > FPS_BASE + 10:
                FPS = FPS_BASE + 10

        # Actualizar el record
        if puntaje > record:
            record = puntaje

        # Si perdio, se guarda el record en el archivo
        if terminado:
            guardar_record(record)

    # 3. Dibujar segun la pantalla actual
    pantalla.fill(NEGRO)

    if estado == "menu":
        dibujar_texto("SNAKE", fuente_grande, VERDE, 60)
        dibujar_texto("Proyecto Integrador", fuente, GRIS, 120)
        for i in range(len(OPCIONES_MENU)):
            if i == opcion_menu:
                dibujar_texto("> " + OPCIONES_MENU[i] + " <", fuente_media, AMARILLO, 180 + i * 50)
            else:
                dibujar_texto(OPCIONES_MENU[i], fuente_media, BLANCO, 180 + i * 50)
        dibujar_texto("Flechas: mover   |   Enter: elegir", fuente, GRIS, 340)

    elif estado == "nombre":
        dibujar_texto("Registro del jugador", fuente_media, VERDE, 80)
        dibujar_texto("Escribe tu nombre:", fuente, BLANCO, 150)
        dibujar_texto(nombre + "_", fuente_media, AMARILLO, 190)
        dibujar_texto("Enter: continuar   |   Esc: volver", fuente, GRIS, 340)

    elif estado == "dificultad":
        dibujar_texto("Hola, " + nombre, fuente_media, VERDE, 60)
        dibujar_texto("Elige la dificultad:", fuente, BLANCO, 120)
        for i in range(len(NIVELES)):
            if i == opcion_nivel:
                dibujar_texto("> " + NIVELES[i][0] + " - " + str(NIVELES[i][2]) + " obstaculos <", fuente_media, AMARILLO, 170 + i * 45)
            else:
                dibujar_texto(NIVELES[i][0] + " - " + str(NIVELES[i][2]) + " obstaculos", fuente_media, BLANCO, 170 + i * 45)
        dibujar_texto("Flechas: mover   |   Enter: jugar   |   Esc: volver", fuente, GRIS, 340)

    elif estado == "juego":
        # Comida
        pygame.draw.rect(pantalla, ROJO, (comida[0], comida[1], TAMANO_BLOQUE, TAMANO_BLOQUE))

        # Obstaculos
        for obstaculo in obstaculos:
            pygame.draw.rect(pantalla, GRIS_OBSTACULO, (obstaculo[0], obstaculo[1], TAMANO_BLOQUE, TAMANO_BLOQUE))
            pygame.draw.rect(pantalla, GRIS_BORDE, (obstaculo[0], obstaculo[1], TAMANO_BLOQUE, TAMANO_BLOQUE), 2)

        # Cuerpo de la serpiente
        for parte in cuerpo:
            pygame.draw.rect(pantalla, VERDE_CLARO, (parte[0], parte[1], TAMANO_BLOQUE, TAMANO_BLOQUE))

        # Cabeza de la serpiente
        pygame.draw.rect(pantalla, VERDE, (posicion_x, posicion_y, TAMANO_BLOQUE, TAMANO_BLOQUE))

        # Datos del jugador, puntaje y record
        texto = fuente.render(nombre + " (" + NIVELES[opcion_nivel][0] + ")   Puntaje: " + str(puntaje) + "   Record: " + str(record), True, BLANCO)
        pantalla.blit(texto, (10, 5))

        # Mensajes
        if pausa:
            dibujar_texto("PAUSA", fuente_grande, BLANCO, ALTO // 2 - 30)

        if terminado:
            dibujar_texto("GAME OVER", fuente_grande, ROJO, ALTO // 2 - 60)
            dibujar_texto("R = reiniciar   |   M = menu", fuente, BLANCO, ALTO // 2 + 5)

    pygame.display.update()

    # 4. Controlar la velocidad (en los menus es fija, en el juego depende del nivel)
    if estado == "juego":
        reloj.tick(FPS)
    else:
        reloj.tick(30)

# Cerrar Pygame
pygame.quit()
sys.exit()