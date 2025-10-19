import pyautogui

CAPTURE_REGION = (1238, 776, 1428, 831)

screenshot = pyautogui.screenshot(region=(
    CAPTURE_REGION[0],
    CAPTURE_REGION[1],
    CAPTURE_REGION[2] - CAPTURE_REGION[0],
    CAPTURE_REGION[3] - CAPTURE_REGION[1]
))
screenshot.show()
