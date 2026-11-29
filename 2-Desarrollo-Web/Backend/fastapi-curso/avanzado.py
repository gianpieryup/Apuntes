from fastapi import FastAPI, HTTPException, Query, Path
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI()

# Modelos de datos con Pydantic
class Item(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=50)
    descripcion: Optional[str] = Field(None, max_length=200)
    precio: float = Field(..., gt=0)
    stock: int = Field(default=0, ge=0)

# Base de datos en memoria (simulada)
items_db = {
    1: {"id": 1, "nombre": "Laptop", "descripcion": "Laptop HP", "precio": 999.99, "stock": 10},
    2: {"id": 2, "nombre": "Mouse", "descripcion": "Mouse inalámbrico", "precio": 29.99, "stock": 50},
}

# CRUD completo

# CREATE - Crear un nuevo item
@app.post("/items/", response_model=dict, status_code=201)
def crear_item(item: Item):
    nuevo_id = max(items_db.keys()) + 1 if items_db else 1
    item_dict = item.dict()
    item_dict["id"] = nuevo_id
    items_db[nuevo_id] = item_dict
    return item_dict

# READ - Obtener todos los items
@app.get("/items/", response_model=List[dict])
def obtener_items(skip: int = 0, limit: int = 10):
    return list(items_db.values())[skip:skip + limit]

# READ - Obtener un item específico
@app.get("/items/{item_id}", response_model=dict)
def obtener_item(item_id: int = Path(..., gt=0)):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return items_db[item_id]

# UPDATE - Actualizar un item
@app.put("/items/{item_id}", response_model=dict)
def actualizar_item(item_id: int, item: Item):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    
    item_dict = item.dict()
    item_dict["id"] = item_id
    items_db[item_id] = item_dict
    return item_dict

# DELETE - Eliminar un item
@app.delete("/items/{item_id}")
def eliminar_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    
    del items_db[item_id]
    return {"mensaje": "Item eliminado correctamente"}

# Búsqueda con parámetros query
@app.get("/items/buscar/")
def buscar_items(
    nombre: Optional[str] = Query(None, min_length=1),
    precio_min: Optional[float] = Query(None, gt=0),
    precio_max: Optional[float] = Query(None, gt=0)
):
    resultados = []
    for item in items_db.values():
        if nombre and nombre.lower() not in item["nombre"].lower():
            continue
        if precio_min and item["precio"] < precio_min:
            continue
        if precio_max and item["precio"] > precio_max:
            continue
        resultados.append(item)
    
    return {"resultados": resultados, "total": len(resultados)}
