# Juego de la Serpiente (Snake)

Proyecto académico de la asignatura Lógica de Programación (Autónomo 2).
Desarrollo del videojuego clásico Snake con Python y Pygame.

## Objetivo
Aplicar los conocimientos de lógica de programación (condicionales,
bucles y organización del código) mediante la creación de un videojuego.

## Tecnologías
- Python
- Pygame
- Visual Studio Code
- Git y GitHub
- RAPTOR (diagrama de flujo)

## Estructura del repositorio
- `main.py`: código del juego
- `requirements.txt`: dependencias del proyecto
- `diagramas/`: diagramas de flujo, de casos de uso y de arquitectura

## Avances del proyecto

### Versión 1 (Paso 1)
- Configuración del repositorio y del entorno de desarrollo.
- Diagramas de flujo cargados en la carpeta `diagramas/`.
- Creación de la ventana del juego.
- Representación de la serpiente.
- Movimiento automático y cambio de dirección con las flechas del teclado.

### Próximas versiones (Paso 2)
- Comida en posiciones aleatorias y crecimiento de la serpiente.
- Puntaje y récord.
- Colisiones con los bordes y con el propio cuerpo.
- Fin del juego y reinicio.

## Instalación
Instalar las dependencias:

    pip install -r 

## Ejecución

    python main.py

## Estado
# Juego de la Serpiente (Snake)

Proyecto académico de la asignatura Lógica de Programación (Autónomo 2).
Desarrollo del videojuego clásico Snake con Python y Pygame.

## Objetivo
Aplicar los conocimientos de lógica de programación (condicionales,
bucles y organización del código) mediante la creación de un videojuego.

## Tecnologías
- Python
- Pygame
- Visual Studio Code
- Git y GitHub
- RAPTOR (diagrama de flujo)

## Estructura del repositorio
- `main.py`: código del juego
- `requirements.txt`: dependencias del proyecto
- `diagramas/`: diagramas de flujo (archivo de RAPTOR e imagen)
- `.gitignore`: archivos que Git no debe subir

## Instalación
Instalar las dependencias:

    pip install -r requirements.txt

## Ejecución

    python main.py

## Controles
| Tecla | Acción |
| --- | --- |
| Flechas | Mover la serpiente |
| P | Pausar o reanudar |
| R | Reiniciar (cuando se pierde) |
| Esc | Salir |

## Cómo se juega
La serpiente avanza sola por el tablero. El jugador cambia su dirección con las
flechas y debe comer los bloques rojos para crecer y sumar 10 puntos cada vez.
El juego termina si la serpiente choca con los bordes o con su propio cuerpo.

## Funcionalidades
- Movimiento continuo con cambio de dirección por teclado.
- Comida en posiciones aleatorias, que nunca aparece sobre la serpiente.
- Crecimiento de la serpiente y puntaje.
- Detección de colisiones con los bordes y con el propio cuerpo.
- Pantalla de Game Over con opción de reiniciar o salir.
- Pausa y reanudación.
- Récord guardado en un archivo (`record.txt`), que se conserva al cerrar el juego.
- La serpiente no puede girar en sentido contrario.
- Dificultad progresiva: la velocidad aumenta cada 50 puntos hasta un máximo.

## Estructuras de programación utilizadas
- **Condicionales (`if`, `elif`)**: lectura del teclado, colisiones, comida, pausa y reinicio.
- **Bucles**: el ciclo principal `while ejecutando`, la búsqueda de una posición libre para la comida (`while`) y el dibujo del cuerpo (`for`).
- **Listas**: guardan las posiciones del cuerpo de la serpiente.
- **Funciones**: `cargar_record`, `guardar_record`, `crear_comida` y `reiniciar`.
- **Archivos**: lectura y escritura del récord.

## Diagramas
En la carpeta `diagramas/` se encuentra el diagrama de flujo hecho en RAPTOR
(`diagrama_serpiente.rap`) y su imagen. Representa la lógica de movimiento:
lectura de la tecla, condiciones y ciclo que se repite.

## Decisiones de diseño
- El cuerpo se guarda en una lista de posiciones, en lugar de usar clases, para mantener el código simple.
- El récord se guarda en un archivo para que no se pierda al cerrar el juego.
- La dificultad sube sola en lugar de usar un menú, para no agregar pantallas extra.
- Se permite un solo cambio de dirección por cuadro, para evitar que la serpiente se dé la vuelta al presionar dos flechas muy rápido.
- Todo el código está en un solo archivo por simplicidad; si el juego crece, se dividiría en módulos.

## Avances del proyecto
- [x] Paso 1: repositorio, diagrama de flujo y versión inicial (ventana, serpiente y movimiento).
- [x] Paso 2: comida, puntaje, colisiones, pausa, récord y dificultad progresiva.

## Autor
Heymi De la Cruz Cedeño