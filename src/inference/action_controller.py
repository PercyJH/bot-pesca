# src/inference/action_controller.py
import time
import pyautogui
from src.utils import config
from typing import Tuple

_last_action_ts = 0.0

def click_at(x:int, y:int):
    """
    Hace click en pantalla respetando DRY_RUN y cooldown.
    """
    global _last_action_ts
    now = time.time()
    if now - _last_action_ts < config.COOLDOWN_SECS:
        return False, "cooldown"
    _last_action_ts = now

    if config.DRY_RUN:
        print(f"[DRY] Click en ({x},{y})")
        return True, "dry"
    else:
        pyautogui.click(x=x, y=y)
        return True, "clicked"
