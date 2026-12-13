# Juego de la Serpiente (Snake)

**Proyecto Integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas
**Asignatura:** Lógica de Programación

## Integrantes
- Heymi De la Cruz Cedeño (hedela@uide.edu.ec)

## Fecha
12 de diciembre del 2026

## Objetivo del sistema
Desarrollar un videojuego en Python y Pygame que integre los conocimientos de la
asignatura: funcionalidades del sistema, estructuras lógicas (condicionales y
bucles), organización del código y uso de GitHub. El juego busca, además, mostrar
cómo una herramienta tecnológica sencilla puede servir para practicar y aprender
lógica de programación de forma entretenida.

## Descripción de funcionalidades
- **Menú de inicio** con tres opciones: Jugar, Ranking y Salir.
- **Registro del jugador:** el usuario escribe su nombre antes de jugar (hasta 12 caracteres; no se permite dejarlo vacío).
- **Tres niveles de dificultad**, que cambian la velocidad y la cantidad de obstáculos:

| Nivel | Velocidad inicial | Obstáculos |
| --- | --- | --- |
| Fácil | 7 | 2 |
| Normal | 10 | 5 |
| Difícil | 14 | 8 |

- **Movimiento de la serpiente** con las flechas, sin poder girar en sentido contrario.
- **Comida** en posiciones aleatorias que nunca aparecen sobre la serpiente ni sobre un obstáculo.
- **Crecimiento y puntaje:** cada comida suma 10 puntos y alarga la serpiente.
- **Velocidad progresiva:** aumenta cada 50 puntos hasta un máximo.
- **Obstáculos** generados al azar, que terminan la partida si la serpiente los toca.
- **Colisiones** con los bordes, con el propio cuerpo y con los obstáculos.
- **Pausa** y reanudación.
- **Game Over** con opción de reiniciar o volver al menú.
- **Ranking de los 5 mejores puntajes**, con nombre y nivel, guardado en un archivo y conservado al cerrar el juego.
- **Interfaz mejorada:** tablero cuadriculado con un color por nivel, serpiente con ojos, comida en forma de manzana y barra de datos.

## Controles
| Pantalla | Tecla | Acción |
| --- | --- | --- |
| Menús | Flechas arriba/abajo, Enter | Moverse y elegir |
| Registro | Letras, Retroceso, Enter | Escribir el nombre y continuar |
| Juego | Flechas | Cambiar la dirección |
| Juego | P | Pausar o reanudar |
| Game Over | R | Reiniciar |
| Game Over | M | Volver al menú |
| Cualquier pantalla | Esc | Volver o salir |

## Tecnologías
Python, Pygame, Visual Studio Code, Git y GitHub, y RAPTOR (diagrama de flujo del movimiento).

## Instalación y ejecución
Instalar las dependencias:

    pip install -r requirements.txt

Ejecutar el juego:

    python main.py

## Estructura del repositorio
- `main.py`: código del juego
- `requirements.txt`: dependencias (Pygame)
- `diagramas/`: diagramas de funcionalidad y arquitectura
- `ranking.txt`: se crea solo al jugar (no se sube al repositorio)

## Diagramas

### Casos de uso
![Casos de uso](diagramas/1-casos-de-uso.png)
![Flujo de pantallas](diagramas/2-flujo-de-pantallas.png)
![Flujo del ciclo de juego](diagramas/3-flujo-ciclo-de-juego.png)
![Arquitectura](diagramas/4-arquitectura.png)


También está el diagrama de flujo del movimiento hecho en RAPTOR
(`diagramas/diagrama_serpiente.rap`).

## Estructuras de programación utilizadas
- **Condicionales (`if`, `elif`):** lectura del teclado según la pantalla, colisiones, comida, pausa, reinicio y validación del nombre.
- **Bucles:** el ciclo principal `while ejecutando`; la búsqueda de posiciones libres para la comida y los obstáculos (`while`); y el dibujo del tablero, del cuerpo y de los obstáculos (`for`).
- **Listas:** el cuerpo de la serpiente, los obstáculos y el ranking.
- **Funciones:** `partida_nueva`, `crear_comida`, `crear_obstaculos`, `cargar_ranking`, `guardar_ranking`, `agregar_al_ranking`, `dibujar_texto` y `dibujar_texto_en`.
- **Archivos:** lectura y escritura del ranking.
- **Programación funcional:** el ranking se ordena con `sorted` y una función `lambda`.

## Decisiones de diseño
- El cuerpo y los obstáculos se guardan en listas de posiciones, sin clases, para mantener el código simple.
- Se permite un solo cambio de dirección por cuadro, para evitar que la serpiente se dé la vuelta al presionar dos flechas muy rápido.
- La fila central del tablero queda libre de obstáculos, para que la serpiente pueda arrancar sin chocar.
- Todo el código está en un solo archivo por simplicidad.

## Limitaciones y mejoras futuras
- El ranking mezcla puntajes de distintos niveles; una mejora sería un ranking por nivel.
- Los obstáculos se generan al azar y no se garantiza que siempre dejen caminos cómodos.
- Un solo archivo se vuelve difícil de mantener si el proyecto crece; se podría dividir en módulos.
- Posibles extras: comida especial, sonidos y modo para dos jugadores.

## Relación con el impacto de la tecnología
El proyecto muestra cómo una herramienta tecnológica sencilla, como un videojuego,
permite practicar lógica de programación