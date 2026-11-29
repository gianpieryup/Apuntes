# Curso de FastAPI

## ¿Qué es FastAPI?

FastAPI es un framework web moderno y rápido para construir APIs con Python 3.8+. Está basado en:

- **Python type hints**: Usa las anotaciones de tipo de Python para validación automática
- **Pydantic**: Para validación de datos
- **Starlette**: Para el routing web
- **Uvicorn**: ASGI server

## Instalación

```bash
pip install -r requirements.txt
```

## Ejecutar el servidor

```bash
uvicorn main:app --reload
```

El servidor se ejecutará en `http://localhost:8000`

## Documentación automática

FastAPI genera documentación automática:

- **Swagger UI**: http://localhost:8000/docs

## Conceptos básicos

### 1. Rutas (Routes)

Las rutas se definen usando decoradores:

```python
@app.get("/ruta")
def mi_funcion():
    return {"mensaje": "hola"}
```

### 2. Métodos HTTP

- `@app.get()` - Consultar datos
- `@app.post()` - Crear datos
- `@app.put()` - Actualizar datos
- `@app.delete()` - Eliminar datos

### 3. Parámetros

**Parámetros de ruta** (obligatorios):
```python
@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"id": item_id}
```

**Parámetros query** (opcionales):
```python
@app.get("/buscar")
def buscar(q: str = None):
    return {"query": q}
```

### 4. Validación con Pydantic

```python
from pydantic import BaseModel

class Item(BaseModel):
    nombre: str
    precio: float
    descripcion: str = None

@app.post("/items")
def crear_item(item: Item):
    return {"item": item}
```

## Ejemplos en este proyecto

El archivo `main.py` contiene ejemplos de:
- Rutas básicas
- Parámetros de ruta
- Parámetros query
- Métodos POST
- Respuestas HTML

## Próximos pasos

1. Ejecuta el servidor con `uvicorn main:app --reload`
2. Visita http://localhost:8000/docs para ver la documentación interactiva
3. Experimenta con las diferentes rutas
4. Agrega nuevas rutas y funcionalidades
