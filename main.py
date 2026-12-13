import pygame
import sys
import random

# Inicializar Pygame
pygame.init()

# ---------------- CONFIGURACION ----------------
ANCHO = 600
ALTO = 400
TAMANO_BLOQUE = 20
DESPLAZ_Y = 30          # alto de la barra de datos que va arriba del tablero

pantalla = pygame.display.set_mode((ANCHO, ALTO + DESPLAZ_Y))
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
VERDE_MEDIO = (90, 210, 125)
MARRON = (120, 80, 40)
NEGRO_OJO = (10, 10, 10)
COLOR_BARRA = (35, 35, 45)

# Colores del tablero segun el nivel: Facil (verde), Normal (azul), Dificil (rojo)
TABLEROS = [((28, 40, 32), (34, 48, 38)),
            ((28, 32, 46), (34, 39, 54)),
            ((46, 28, 30), (54, 34, 36))]

# Fuentes
fuente = pygame.font.SysFont("Arial", 20)
fuente_media = pygame.font.SysFont("Arial", 28)
fuente_grande = pygame.font.SysFont("Arial", 48)

# Control de velocidad
reloj = pygame.time.Clock()

# Niveles de dificultad: (nombre, velocidad inicial en FPS, cantidad de obstaculos)
NIVELES = [("Facil", 7, 2), ("Normal", 10, 5), ("Dificil", 14, 8)]

# Opciones del menu principal
OPCIONES_MENU = ["Jugar", "Ranking", "Salir"]


# ---------------- FUNCIONES ----------------
def cargar_ranking():
    # Lee el ranking del archivo. Cada linea tiene el formato: nombre,puntaje,nivel
    ranking = []
    try:
        archivo = open("ranking.txt", "r")
        for linea in archivo:
            partes = linea.strip().split(",")
            if len(partes) == 3 and partes[1].isdigit():
                ranking.append((partes[0], int(partes[1]), partes[2]))
        archivo.close()
    except:
        pass   # si el archivo no existe todavia, el ranking empieza vacio
    # Se ordena de mayor a menor puntaje y se dejan solo los 5 mejores
    return sorted(ranking, key=lambda r: r[1], reverse=True)[:5]


def guardar_ranking(ranking):
    # Guarda el ranking en el archivo, una linea por jugador
    archivo = open("ranking.txt", "w")
    for r in ranking:
        archivo.write(r[0] + "," + str(r[1]) + "," + r[2] + "\n")
    archivo.close()


def agregar_al_ranking(ranking, nombre, puntaje, nivel):
    # Agrega el nuevo puntaje, ordena de mayor a menor y deja los 5 mejores
    nuevo = ranking + [(nombre, puntaje, nivel)]
    return sorted(nuevo, key=lambda r: r[1], reverse=True)[:5]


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


def dibujar_texto_en(texto, tipo_fuente, color, x, y):
    # Dibuja un texto en la posicion (x, y). Se usa para las columnas del ranking
    pantalla.blit(tipo_fuente.render(texto, True, color), (x, y))


# ---------------- VARIABLES DEL JUEGO ----------------
estado = "menu"            # pantalla actual: menu, nombre, dificultad o juego
opcion_menu = 0            # opcion seleccionada en el menu
opcion_nivel = 1           # nivel seleccionado (empieza en Normal)
nombre = ""                # nombre del jugador
FPS_BASE = 10              # velocidad inicial segun la dificultad
FPS = FPS_BASE

posicion_x, posicion_y, velocidad_x, velocidad_y, cuerpo, comida, obstaculos, largo, puntaje, pausa, terminado = partida_nueva(0)
ranking = cargar_ranking()    # lista con los 5 mejores puntajes
record = ranking[0][1] if len(ranking) > 0 else 0
puesto_ranking = 0         # puesto que obtuvo el jugador en la ultima partida (0 = ninguno)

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
                    elif opcion_menu == 1:
                        estado = "ranking"
                    else:
                        ejecutando = False
                elif evento.key == pygame.K_ESCAPE:
                    ejecutando = False

            # ----- Pantalla: RANKING -----
            elif estado == "ranking":
                if evento.key == pygame.K_RETURN or evento.key == pygame.K_ESCAPE:
                    estado = "menu"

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
                    puesto_ranking = 0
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
                    puesto_ranking = 0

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

        # Si perdio, se registra el puntaje en el ranking
        if terminado and puntaje > 0:
            nivel_actual = NIVELES[opcion_nivel][0]
            ranking = agregar_al_ranking(ranking, nombre, puntaje, nivel_actual)
            guardar_ranking(ranking)
            # Se busca en que puesto quedo (0 si no entro al top 5)
            if (nombre, puntaje, nivel_actual) in ranking:
                puesto_ranking = ranking.index((nombre, puntaje, nivel_actual)) + 1

    # 3. Dibujar segun la pantalla actual
    pantalla.fill(NEGRO)

    if estado == "menu":
        dibujar_texto("SNAKE", fuente_grande, VERDE, 60)
        dibujar_texto("Proyecto Integrador", fuente, GRIS, 120)
        for i in range(len(OPCIONES_MENU)):
            if i == opcion_menu:
                dibujar_texto("> " + OPCIONES_MENU[i] + " <", fuente_media, AMARILLO, 170 + i * 45)
            else:
                dibujar_texto(OPCIONES_MENU[i], fuente_media, BLANCO, 170 + i * 45)
        dibujar_texto("Flechas: mover   |   Enter: elegir", fuente, GRIS, 340)

    elif estado == "ranking":
        dibujar_texto("Mejores puntajes", fuente_media, VERDE, 30)
        if len(ranking) == 0:
            dibujar_texto("Todavia no hay puntajes. Se el primero!", fuente, GRIS, 170)
        else:
            dibujar_texto_en("Jugador", fuente, GRIS, 110, 90)
            dibujar_texto_en("Puntos", fuente, GRIS, 340, 90)
            dibujar_texto_en("Nivel", fuente, GRIS, 440, 90)
            for i in range(len(ranking)):
                if i == 0:
                    color = AMARILLO
                else:
                    color = BLANCO
                dibujar_texto_en(str(i + 1) + ". " + ranking[i][0], fuente_media, color, 110, 120 + i * 45)
                dibujar_texto_en(str(ranking[i][1]), fuente_media, color, 340, 120 + i * 45)
                dibujar_texto_en(ranking[i][2], fuente, color, 440, 126 + i * 45)
        dibujar_texto("Enter o Esc: volver", fuente, GRIS, 350)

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

        # Tablero cuadriculado en dos tonos (cambia segun el nivel)
        color_1 = TABLEROS[opcion_nivel][0]
        color_2 = TABLEROS[opcion_nivel][1]
        for fila in range(ALTO // TAMANO_BLOQUE):
            for columna in range(ANCHO // TAMANO_BLOQUE):
                if (fila + columna) % 2 == 0:
                    color = color_1
                else:
                    color = color_2
                pygame.draw.rect(pantalla, color, (columna * TAMANO_BLOQUE, fila * TAMANO_BLOQUE + DESPLAZ_Y, TAMANO_BLOQUE, TAMANO_BLOQUE))

        # Obstaculos (piedras)
        for obstaculo in obstaculos:
            ox = obstaculo[0]
            oy = obstaculo[1] + DESPLAZ_Y
            pygame.draw.rect(pantalla, GRIS_BORDE, (ox + 1, oy + 1, TAMANO_BLOQUE - 2, TAMANO_BLOQUE - 2), border_radius=4)
            pygame.draw.rect(pantalla, GRIS_OBSTACULO, (ox + 3, oy + 3, TAMANO_BLOQUE - 6, TAMANO_BLOQUE - 6), border_radius=3)

        # Comida (una manzana)
        cx = comida[0] + TAMANO_BLOQUE // 2
        cy = comida[1] + TAMANO_BLOQUE // 2 + DESPLAZ_Y
        pygame.draw.circle(pantalla, ROJO, (cx, cy), 8)
        pygame.draw.circle(pantalla, (255, 150, 150), (cx - 3, cy - 3), 2)      # brillo
        pygame.draw.line(pantalla, MARRON, (cx, cy - 7), (cx, cy - 11), 2)      # tallo
        pygame.draw.ellipse(pantalla, VERDE, (cx + 1, cy - 12, 6, 4))           # hoja

        # Cuerpo de la serpiente (colores alternados y esquinas redondeadas)
        for i in range(len(cuerpo)):
            parte = cuerpo[i]
            if i % 2 == 0:
                color = VERDE_CLARO
            else:
                color = VERDE_MEDIO
            pygame.draw.rect(pantalla, color, (parte[0] + 1, parte[1] + DESPLAZ_Y + 1, TAMANO_BLOQUE - 2, TAMANO_BLOQUE - 2), border_radius=6)

        # Cabeza de la serpiente
        hx = posicion_x
        hy = posicion_y + DESPLAZ_Y
        pygame.draw.rect(pantalla, VERDE, (hx + 1, hy + 1, TAMANO_BLOQUE - 2, TAMANO_BLOQUE - 2), border_radius=7)

        # Los ojos miran hacia donde avanza la serpiente
        if velocidad_x > 0:
            ojo_1 = (hx + 14, hy + 6)
            ojo_2 = (hx + 14, hy + 14)
        elif velocidad_x < 0:
            ojo_1 = (hx + 6, hy + 6)
            ojo_2 = (hx + 6, hy + 14)
        elif velocidad_y < 0:
            ojo_1 = (hx + 6, hy + 6)
            ojo_2 = (hx + 14, hy + 6)
        else:
            ojo_1 = (hx + 6, hy + 14)
            ojo_2 = (hx + 14, hy + 14)
        for ojo in (ojo_1, ojo_2):
            pygame.draw.circle(pantalla, BLANCO, ojo, 3)
            pygame.draw.circle(pantalla, NEGRO_OJO, ojo, 1)

        # Barra de datos (se dibuja al final para quedar sobre el tablero)
        pygame.draw.rect(pantalla, COLOR_BARRA, (0, 0, ANCHO, DESPLAZ_Y))
        texto_jugador = fuente.render(nombre + " (" + NIVELES[opcion_nivel][0] + ")", True, BLANCO)
        pantalla.blit(texto_jugador, (10, 4))
        dibujar_texto("Puntaje: " + str(puntaje), fuente, AMARILLO, 4)
        texto_record = fuente.render("Record: " + str(record), True, BLANCO)
        pantalla.blit(texto_record, (ANCHO - texto_record.get_width() - 10, 4))

        # Mensajes (con un recuadro oscuro para que se lean bien)
        centro_y = ALTO // 2 + DESPLAZ_Y

        if pausa:
            pygame.draw.rect(pantalla, NEGRO, (ANCHO // 2 - 110, centro_y - 40, 220, 80), border_radius=8)
            pygame.draw.rect(pantalla, GRIS, (ANCHO // 2 - 110, centro_y - 40, 220, 80), 2, border_radius=8)
            dibujar_texto("PAUSA", fuente_grande, BLANCO, centro_y - 30)

        if terminado:
            pygame.draw.rect(pantalla, NEGRO, (ANCHO // 2 - 190, centro_y - 75, 380, 145), border_radius=8)
            pygame.draw.rect(pantalla, GRIS, (ANCHO // 2 - 190, centro_y - 75, 380, 145), 2, border_radius=8)
            dibujar_texto("GAME OVER", fuente_grande, ROJO, centro_y - 60)
            dibujar_texto("R = reiniciar   |   M = menu", fuente, BLANCO, centro_y + 5)
            if puesto_ranking > 0:
                dibujar_texto("Entraste al ranking: puesto " + str(puesto_ranking), fuente, AMARILLO, centro_y + 40)

    pygame.display.update()

    # 4. Controlar la velocidad (en los menus es fija, en el juego depende del nivel)
    if estado == "juego":
        reloj.tick(FPS)
    else:
        reloj.tick(30)

# Cerrar Pygame
pygame.quit()
sys.exit()