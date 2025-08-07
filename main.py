from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "¡Hola mundo desde FastAPI!"}

@app.get("/hello/{name}")
def read_name(name: str):
    return {"message": f"Hola, {name}. Bienvenido a tu primera API."}

@app.get("/saludo")
def saludo():
    return {"saludo": "¡Este es otro endpoint simple!"}
