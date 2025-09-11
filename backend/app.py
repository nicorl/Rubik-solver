from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from utils import procesar_imagen, convertir_a_formato_kociemba
from kociemba import solve
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://tu-frontend-en-render.onrender.com"],
    allow_methods=["*"],
    allow_headers=["*"]
)
app.mount("/frontend", StaticFiles(directory="../frontend", html=True), name="frontend")

@app.get("/", response_class=RedirectResponse, include_in_schema=False)
async def home():
    return "/frontend/index.html"

@app.post("/resolver/")
async def resolver_rubik(
    up: UploadFile = File(...),
    down: UploadFile = File(...),
    left: UploadFile = File(...),
    right: UploadFile = File(...),
    front: UploadFile = File(...),
    back: UploadFile = File(...)
):
    try:
        # procesar cada cara
        U = procesar_imagen(await up.read())
        D = procesar_imagen(await down.read())
        L = procesar_imagen(await left.read())
        R = procesar_imagen(await right.read())
        F = procesar_imagen(await front.read())
        B = procesar_imagen(await back.read())
        
        estado = U + R + F + D + L + B  # kociemba espera este orden
        estado_final = convertir_a_formato_kociemba(estado)
        print(estado_final)
        solucion = solve(estado_final)
        return {"solucion": solucion}
    except Exception as e:
        return {"error": str(e)}
