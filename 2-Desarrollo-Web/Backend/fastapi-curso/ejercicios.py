"""
EJERCICIOS PRÁCTICOS DE FASTAPI

Instrucciones:
1. Copia cada ejercicio en un archivo separado
2. Resuelve el problema
3. Ejecuta con uvicorn y prueba con /docs
"""

# ============================================
# EJERCICIO 1: API de Tareas (TODO List)
# ============================================
"""
Crea una API simple para gestionar tareas con las siguientes rutas:

- GET /tareas - Obtener todas las tareas
- GET /tareas/{id} - Obtener una tarea específica
- POST /tareas - Crear una nueva tarea
- PUT /tareas/{id} - Actualizar una tarea
- DELETE /tareas/{id} - Eliminar una tarea

Modelo de Tarea:
- id: int
- titulo: str
- descripcion: str (opcional)
- completada: bool (default False)
"""

# Tu solución aquí:


# ============================================
# EJERCICIO 2: API de Usuarios con Validación
# ============================================
"""
Crea una API de usuarios con validación estricta:

- POST /usuarios/registro - Registrar usuario
  - email: debe ser válido (usa validación de Pydantic)
  - password: mínimo 8 caracteres
  - nombre: obligatorio, min 2 caracteres
  - edad: opcional, debe ser >= 18

- GET /usuarios/{email} - Obtener usuario por email
- GET /usuarios - Listar todos los usuarios
"""

# Tu solución aquí:


# ============================================
# EJERCICIO 3: API de Productos con Filtros
# ============================================
"""
Crea una API de productos con búsqueda avanzada:

- GET /productos - Listar productos con filtros:
  - categoria (query param, opcional)
  - precio_min (query param, opcional)
  - precio_max (query param, opcional)
  - disponible (query param, opcional, bool)

- POST /productos - Crear producto
- GET /productos/{id} - Obtener producto por ID

Modelo de Producto:
- id: int
- nombre: str
- categoria: str
- precio: float
- disponible: bool (default True)
"""

# Tu solución aquí:


# ============================================
# EJERCICIO 4: API de Cálculos
# ============================================
"""
Crea una API de cálculos matemáticos:

- GET /calcular/suma?a=5&b=3 - Sumar dos números
- GET /calcular/resta?a=5&b=3 - Restar dos números
- GET /calcular/multiplicacion?a=5&b=3 - Multiplicar
- GET /calcular/division?a=10&b=2 - Dividir
  - Manejar división por cero con HTTPException

- POST /calcular/operaciones - Recibir lista de operaciones
  Body: {"operaciones": [{"op": "suma", "a": 5, "b": 3}, ...]}
"""

# Tu solución aquí:


# ============================================
# EJERCICIO 5: API de Blog con Rutas Anidadas
# ============================================
"""
Crea una API de blog con estructura anidada:

- GET /posts - Listar posts
- GET /posts/{post_id} - Obtener post
- POST /posts - Crear post
- GET /posts/{post_id}/comentarios - Obtener comentarios de un post
- POST /posts/{post_id}/comentarios - Agregar comentario a un post
- DELETE /posts/{post_id}/comentarios/{comentario_id} - Eliminar comentario

Modelos:
- Post: id, titulo, contenido, autor, fecha
- Comentario: id, post_id, autor, contenido, fecha
"""

# Tu solución aquí:
