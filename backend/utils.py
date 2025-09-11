import cv2
import numpy as np

# colores estándar del cubo en BGR
COLOR_MAP = {
    'W': [255, 255, 255],
    'Y': [0, 255, 255],
    'R': [0, 0, 255],
    'O': [0, 165, 255],
    'B': [255, 0, 0],
    'G': [0, 255, 0]
}

def convertir_a_formato_kociemba(estado):
    """
    Convierte un string de estado del cubo de Rubik de un formato de color
    personalizado a uno compatible con el algoritmo de Kociemba.
    
    Args:
        estado (str): Un string de 54 caracteres con las letras de color.
                      El orden debe ser U, R, F, D, L, B.
    
    Returns:
        str: El string de estado convertido al formato de Kociemba.
    """
    
    # Define el mapeo de los colores que detectas a las caras de Kociemba.
    # W -> U (Up), Y -> R (Right), R -> F (Front), O -> D (Down), B -> L (Left), G -> B (Back)
    mapeo_colores = {
        'W': 'U',
        'Y': 'D',
        'R': 'R',
        'O': 'L',
        'B': 'B',
        'G': 'F'
    }
    
    nuevo_estado = ''
    for char in estado:
        if char in mapeo_colores:
            nuevo_estado += mapeo_colores[char]
        else:
            # En caso de que haya un caracter inesperado, puedes manejarlo aquí.
            # Por ahora, simplemente lo mantendremos para no romper el string.
            nuevo_estado += char
            
    return nuevo_estado

def detectar_color(celda_bgr):
    # celda_bgr: array 3 valores BGR
    min_dist = float('inf')
    color_detectado = None
    for color, bgr in COLOR_MAP.items():
        dist = np.linalg.norm(np.array(bgr)-np.array(celda_bgr))
        if dist < min_dist:
            min_dist = dist
            color_detectado = color
    return color_detectado

def procesar_imagen(imagen_bytes):
    # leer imagen
    nparr = np.frombuffer(imagen_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # suponer que es cuadrada y dividimos en 3x3
    h, w, _ = img.shape
    step_h, step_w = h//3, w//3
    resultado = ''
    for i in range(3):
        for j in range(3):
            celda = img[i*step_h:(i+1)*step_h, j*step_w:(j+1)*step_w]
            color_promedio = np.mean(np.mean(celda, axis=0), axis=0)
            resultado += detectar_color(color_promedio)
    return resultado
