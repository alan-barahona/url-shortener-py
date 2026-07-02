from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

from database import create_short_url, get_original_url

app = FastAPI(title="URL Shortener CLI API")


class URLRequest(BaseModel):
    url: str

@app.get("/")
def home():
    return {"message": "¡Benvenuti all'accorciatore di URL di Alan! API attiva."}


@app.post("/shorten")
def shorten_url(request: URLRequest):
    if not request.url.startswith(("http://", "https://")):
        raise HTTPException(status_code=400, detail="L'URL deve iniziare con http:// or https://")
    
   
    code = create_short_url(request.url)
    
    
    return {
        "original_url": request.url,
        "short_url": f"http://localhost:8000/{code}",
        "code": code
    }


@app.get("/{short_code}")
def redirect_to_url(short_code: str):
   
    original_url = get_original_url(short_code)
    
    if original_url:
       
        return RedirectResponse(url=original_url)
    
    
    raise HTTPException(status_code=404, detail="Codice URL non trovato o non valido")
