import cv2
import numpy as np
import pyautogui

template = cv2.imread("data/templates/boton_pescar.png", cv2.IMREAD_UNCHANGED)
w, h = template.shape[:-1]

while True:
    screenshot = pyautogui.screenshot()
    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    result = cv2.matchTemplate(frame, template, cv2.TM_CCOEFF_NORMED)
    _, max_val, _, max_loc = cv2.minMaxLoc(result)

    if max_val >= 0.6:
        cv2.rectangle(frame, max_loc, (max_loc[0]+h, max_loc[1]+w), (0,255,0), 2)
        print(f"Coincidencia detectada! {max_val}")
    else:
        print("Sin coincidencias...")

    cv2.imshow("Vista previa detección", frame)
    if cv2.waitKey(1) == ord('q'):
        break

cv2.destroyAllWindows()
