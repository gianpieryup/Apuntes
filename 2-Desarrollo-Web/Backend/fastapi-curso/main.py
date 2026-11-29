from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

# Ruta básica - GET
@app.get("/")
def read_root():
    return {"mensaje": "¡Hola! Bienvenido a FastAPI"}

# Ruta con parámetro de ruta
@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id, "nombre": f"Item {item_id}"}

# Ruta con parámetro query opcional
@app.get("/buscar")
def buscar(q: str = None):
    if q:
        return {"resultados": f"Buscando: {q}"}
    return {"mensaje": "No se proporcionó término de búsqueda"}

# Ruta con diferentes métodos HTTP
@app.post("/items")
def crear_item(item: dict):
    return {"mensaje": "Item creado", "item": item}

# Ejemplo de documentación HTML
@app.get("/docs-html", response_class=HTMLResponse)
def docs_html():
    return """
    <html>
        <head>
            <title>FastAPI Curso</title>
        </head>
        <body>
            <h1>Curso de FastAPI</h1>
            <p>Visita <a href="/docs">/docs</a> para ver la documentación interactiva</p>
        </body>
    </html>
    """
