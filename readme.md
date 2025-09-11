# Solver del cubo de rubik
Este proyecto permite, subiendo las 6 caras de un cubo de rubik, obtener instrucciones precisas de cómo solucionarlo de forma eficiente.

Este proyecto lo he desarrollado únicamente para hacer algunas pruebas con FastAPI, y una integración de frontend para la carga de imágenes. 


## Requisitos

- Python 3.x
- pip

## Configuración del Entorno

1.  **Clona el repositorio:**
    ```bash
    git clone [https://github.com/nicorl/Rubik-solver.git](https://github.com/nicorl/Rubik-solver.git)
    cd Rubik-solver
    ```

2.  **Crea y activa un entorno virtual:**
    ```bash
    python -m venv venv
    # En Windows:
    venv\Scripts\activate
    # En macOS/Linux:
    source venv/bin/activate
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

## Ejecución del Proyecto

Para arrancar la aplicación en modo de desarrollo, usa el siguiente comando:

```bash
uvicorn main:app --reload
```
