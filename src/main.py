import cv2
import numpy as np
import pyautogui
import time

# ------------------------
# CONFIGURACIÓN DE REGIONES
# ------------------------

# Área de juego principal (antes del minijuego)
GAME_REGION = (215, 145, 1550, 790)  # (left, top, width, height)

# Área del minijuego (barra de pesca)
MINIGAME_REGION = (0, 0, 190, 55)  # Ajustar según posición en pantalla

# Umbral de coincidencia para detección de imagen
THRESHOLD = 0.7

# ------------------------
# CARGA DE IMÁGENES
# ------------------------
anzuelo_normal = cv2.imread("templates/anzuelo_normal.png")
anzuelo_hundido = cv2.imread("templates/anzuelo_hundido.png")
anzuelo_minijuego = cv2.imread("templates/anzuelo_minijuego.png")

if anzuelo_normal is None or anzuelo_hundido is None or anzuelo_minijuego is None:
    raise FileNotFoundError("Asegúrate de tener todas las imágenes en templates/")

# ------------------------
# FUNCIONES AUXILIARES
# ------------------------

def screenshot(region):
    """Captura pantalla de un área específica y la devuelve como array BGR."""
    image = pyautogui.screenshot(region=region)
    return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

def detect_template(screen, template, threshold=THRESHOLD):
    """Detecta la plantilla en la pantalla. Devuelve coordenadas del centro si encuentra, sino None."""
    res = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
    loc = np.where(res >= threshold)
    if loc[0].size > 0:
        y, x = loc[0][0], loc[1][0]
        h, w = template.shape[:2]
        return (x + w//2, y + h//2)
    return None

def click_mantenido(pos, duration=0.1):
    """Click mantenido en una posición (x,y)."""
    pyautogui.mouseDown(pos)
    time.sleep(duration)
    pyautogui.mouseUp(pos)

def click_rapido(pos):
    """Click rápido en una posición (x,y)."""
    pyautogui.click(pos)

# ------------------------
# LÓGICA PRINCIPAL
# ------------------------

def lanzar_caña():
    """Función para lanzar la caña y esperar a pez."""
    while True:
        screen = screenshot(GAME_REGION)
        pos_normal = detect_template(screen, anzuelo_normal)
        if pos_normal:
            # Lanzar caña con click mantenido 1s
            click_mantenido(pos_normal, duration=1.0)
            print("Caña lanzada")
            return pos_normal
        else:
            # No detecta nada → lanzar caña de todas formas
            center_x = GAME_REGION[2] // 2 + GAME_REGION[0]
            center_y = GAME_REGION[3] // 2 + GAME_REGION[1]
            click_mantenido((center_x, center_y), duration=1.0)
            print("No detecta anzuelo, reiniciando lanzamiento")
            time.sleep(0.5)

def detectar_cambio(pos_inicial):
    """Detecta cuando el anzuelo se hunde cerca de la posición inicial."""
    x, y = pos_inicial
    region = (x-50, y-50, 100, 100)  # área pequeña alrededor del anzuelo
    while True:
        screen = screenshot(region)
        pos_hundido = detect_template(screen, anzuelo_hundido)
        if pos_hundido:
            click_rapido((x, y))
            print("Anzuelo hundido, entrando al minijuego")
            return
        time.sleep(0.05)

def run_minijuego():
    """Control proporcional del anzuelo dentro del minijuego"""
    barra_left, barra_top, barra_w, barra_h = MINIGAME_REGION
    centro = barra_w // 2

    while True:
        screen = screenshot(MINIGAME_REGION)
        pos = detect_template(screen, anzuelo_minijuego)
        if pos:
            x_pos, _ = pos
            distancia = x_pos - centro
            if abs(distancia) < 5:
                continue  # ya está centrado
            elif distancia < 0:
                # anzuelo a la izquierda → click mantenido para mover derecha
                click_mantenido((barra_left + x_pos, barra_top + 20), duration=0.05 + abs(distancia)/50)
            else:
                # anzuelo a la derecha → no hacer click, deja que se vaya a la izquierda
                time.sleep(0.05)
        else:
            print("Minijuego terminado, volviendo a lanzar caña")
            return

# ------------------------
# CICLO INFINITO
# ------------------------
while True:
    pos = lanzar_caña()
    detectar_cambio(pos)
    run_minijuego()
