from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class Mensaje(BaseModel):
    texto: str
    prioridad: int = 1
    campo_interno: str
    
@router.get("/")
def read_root() -> dict[str, str]:
    return {
        "mensaje": "Hola desde FastAPI + uv", 
        "autor": "Ing. Francisco Higuera",
        "version": "0.1.0"
        }

@router.get("/francisco")
def endpoint_francisco() -> Mensaje:
    return Mensaje(texto="Hola", campo_interno="desde francisco link")

@router.get("/higuera", response_model=Mensaje)
def endpoint_higuera():
    return {
        "texto": "Hola Francisco Higuera", 
        "prioridad": 5, 
        "campo_interno": "imprime desde endpoint higuera"}


@router.get("/campo-extra", response_model=Mensaje)
def endpoint_campo_extra():
    return {
        "texto": "Hola Francisco", 
        "prioridad": 5, 
        "campo_interno": "si debe salir incluido en el modelo",
        "campo_extra": "no debería salir",
        }