# src/capture/collector.py
import mss
import numpy as np
import cv2
from typing import Optional, Dict

def capture_region(region: Optional[Dict] = None):
    """
    Captura la región especificada y devuelve una imagen BGR (OpenCV).
    region: dict with keys top,left,width,height or None for full monitor[1].
    """
    with mss.mss() as sct:
        mon = region or sct.monitors[1]
        sct_img = sct.grab(mon)
        img = np.array(sct_img)
        # convierte BGRA->BGR
        return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
