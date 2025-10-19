# src/utils/config.py
# Configuración central del proyecto

# Región de captura: usar None para pantalla completa, o dict con top,left,width,height
# Ejemplo para monitor D:\ ajustar según tu pantalla: {"top": 100, "left": 100, "width": 800, "height": 600}
CAPTURE_REGION = (807, 518, 1860, 1088)

# Rutas a plantillas (templates) que usarás para matching. Crea templates con screenshots.
TEMPLATE_PATH = "data/templates/anzuelo_minijuego_01.jpg"

# Umbral de matching (0..1). Baja -> más sensible (falsos positivos), Alto -> más estricto.
MATCH_THRESHOLD = 0.80

# Coordenadas donde hacer click (relativas a la pantalla)
# Si usas region especifica, usa coordenadas absolutas de pantalla.
CLICK_X = 500
CLICK_Y = 400

# Tiempo mínimo entre acciones (segundos)
COOLDOWN_SECS = 0.5

# Si True no se ejecutan clicks, solo se loguea lo que pasaría.
DRY_RUN = True

# Log
LOG_PATH = "logs/inference.log"
