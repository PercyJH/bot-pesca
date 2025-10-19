# src/vision/detector.py
import cv2
import numpy as np
from typing import Tuple, List

def load_template(path: str):
    tpl = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if tpl is None:
        raise FileNotFoundError(f"Template not found: {path}")
    # convertir a BGR si viene con alfa
    if tpl.shape[2] == 4:
        tpl = cv2.cvtColor(tpl, cv2.COLOR_BGRA2BGR)
    return tpl

def match_template(frame: np.ndarray, template: np.ndarray, threshold: float = 0.8) -> List[Tuple[int,int,float]]:
    """
    Realiza template matching y devuelve lista de (x_center, y_center, score)
    """
    # convertir a gris (mejor robustez)
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_tpl = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

    res = cv2.matchTemplate(gray_frame, gray_tpl, cv2.TM_CCOEFF_NORMED)
    loc = np.where(res >= threshold)
    matches = []
    h, w = gray_tpl.shape
    for pt in zip(*loc[::-1]):  # pt = (x, y) esquina superior izquierda
        x_center = int(pt[0] + w/2)
        y_center = int(pt[1] + h/2)
        score = float(res[pt[1], pt[0]])
        matches.append((x_center, y_center, score))
    return matches

def draw_matches(frame, matches, color=(0,255,0)):
    for x,y,score in matches:
        cv2.circle(frame, (x,y), 10, color, 2)
        cv2.putText(frame, f"{score:.2f}", (x+12,y+4), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
    return frame
