# src/main.py
import time
import cv2
from src.capture.collector import capture_region
from src.vision.detector import load_template, match_template, draw_matches
from src.inference.action_controller import click_at
from src.utils import config
import os
#import requests
#from dotenv import load_dotenv

#load_dotenv()
"""
def main():
    print("Bienvenido al bot de pesca!")
    api_key = os.getenv("API_KEY")
    if api_key:
        print("Clave API cargada correctamente.")
    else:
        print("No se encontró la clave API.")
"""

def ensure_dirs():
    os.makedirs(os.path.dirname(config.LOG_PATH), exist_ok=True)
    os.makedirs("data/templates", exist_ok=True)

def main_loop():
    ensure_dirs()
    tpl = load_template(config.TEMPLATE_PATH)
    print("🎯 BOT-PESCA iniciado (modo consola). DRY_RUN =", config.DRY_RUN)
    try:
        while True:
            frame = capture_region(config.CAPTURE_REGION)
            matches = match_template(frame, tpl, threshold=config.MATCH_THRESHOLD)
            if matches:
                best = max(matches, key=lambda m: m[2])
                x, y, score = best
                print(f"[DETECT] match={score:.3f} en ({x},{y})")
                click_at(x, y)
            else:
                print("Sin coincidencias...")
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("Bot detenido por el usuario.")

if __name__ == "__main__":
    main_loop()