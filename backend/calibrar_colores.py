import cv2
import numpy as np

# El mapa de colores actual que quieres calibrar
# BGR
COLOR_MAP = {
    'W': [255, 255, 252],  # Blanco
    'Y': [0, 214, 254],    # Amarillo
    'R': [51, 18, 183],      # Rojo
    'O': [0, 87, 255],    # Naranja
    'B': [173, 70, 0],      # Azul
    'G': [71, 155, 0]       # Verde
}

def detectar_color(celda_bgr):
    """
    Detecta el color más cercano del COLOR_MAP para una celda.
    """
    min_dist = float('inf')
    color_detectado = None
    for color, bgr in COLOR_MAP.items():
        dist = np.linalg.norm(np.array(bgr) - np.array(celda_bgr))
        if dist < min_dist:
            min_dist = dist
            color_detectado = color
            #print(celda_bgr, color_detectado)
    return color_detectado

def procesar_imagen_y_visualizar(imagen_path):
    """
    Procesa una imagen, la divide en 3x3, detecta el color de cada celda
    y muestra una ventana con la visualización.
    """
    try:
        # Leer la imagen desde la ruta
        img = cv2.imread(imagen_path)
        if img is None:
            print(f"Error: No se pudo leer la imagen en {imagen_path}")
            return None

        # Redimensionar para una mejor visualización (opcional)
        img_visual = cv2.resize(img, (450, 450))
        h, w, _ = img_visual.shape
        step_h, step_w = h // 3, w // 3
        
        resultado = ''

        # Crear una copia de la imagen para la visualización
        img_final = img_visual.copy()
        
        for i in range(3):
            for j in range(3):
                # Extraer la celda
                celda = img_visual[i * step_h:(i + 1) * step_h, j * step_w:(j + 1) * step_w]
                
                # Calcular el color promedio de la celda
                color_promedio = np.mean(np.mean(celda, axis=0), axis=0).astype(int)
                
                # Detectar el color más cercano
                color_detectado = detectar_color(color_promedio)
                resultado += color_detectado

                # --- Visualización ---
                
                # Dibujar un cuadrado con el color promedio en la celda
                cv2.rectangle(img_final, (j * step_w, i * step_h), ((j + 1) * step_w, (i + 1) * step_h), tuple(color_promedio.tolist()), 5)
                
                # Poner el texto con el color detectado
                font = cv2.FONT_HERSHEY_SIMPLEX
                text = color_detectado
                text_size, _ = cv2.getTextSize(text, font, 1.5, 2)
                text_x = j * step_w + (step_w - text_size[0]) // 2
                text_y = i * step_h + (step_h + text_size[1]) // 2
                cv2.putText(img_final, text, (text_x, text_y), font, 1.5, (0, 0, 0), 2, cv2.LINE_AA)
                
        # Mostrar la imagen
        cv2.imshow("Calibracion de Colores", img_final)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        return resultado
    except Exception as e:
        print(f"Ocurrió un error: {e}")
        return None

# --- Ejemplo de uso ---
if __name__ == '__main__':
    imagen_a_probar = '../tests/002/right.png' # Cambia esto a la ruta de tu imagen
    resultado = procesar_imagen_y_visualizar(imagen_a_probar)
    
    if resultado:
        print(f"El resultado de la detección es: {resultado}")
