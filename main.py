from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
# Importamos las funciones que creamos y blindamos en tu database.py
from database import create_short_url, get_original_url

app = FastAPI(title="URL Shortener CLI API")

# Creamos un modelo de Pydantic para validar los datos que entran por POST
class URLRequest(BaseModel):
    url: str

@app.get("/")
def home():
    return {"message": "¡Benvenuti all'accorciatore di URL di Alan! API attiva."}

# Endpoint 1: Recibe la URL larga y devuelve el código corto
@app.post("/shorten")
def shorten_url(request: URLRequest):
    if not request.url.startswith(("http://", "https://")):
        raise HTTPException(status_code=400, detail="L'URL deve iniziare con http:// or https://")
    
    # Usamos tu función de base de datos
    code = create_short_url(request.url)
    
    # Devolvemos cómo quedaría el link acortado localmente
    return {
        "original_url": request.url,
        "short_url": f"http://localhost:8000/{code}",
        "code": code
    }

# Endpoint 2: Captura el código y hace la redirección mágica
@app.get("/{short_code}")
def redirect_to_url(short_code: str):
    # Buscamos la URL original en la base de datos usando tu función
    original_url = get_original_url(short_code)
    
    if original_url:
        # Si existe, RedirectResponse hace que el navegador viaje automáticamente a esa web
        return RedirectResponse(url=original_url)
    
    # Si no existe el código, tiramos un clásico error 404
    raise HTTPException(status_code=404, detail="Codice URL non trovato o non valido")
