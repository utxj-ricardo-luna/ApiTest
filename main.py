# main.py
"""
Clase principal para generar los endpoints
de la API Usuarios
"""
from typing import List
from uuid import UUID, uuid4
from fastapi import FastAPI,HTTPException
from user_model import Genero,Role,Usuario, UpdateUser

app = FastAPI()

db: List[Usuario] = [
    Usuario(
        id=uuid4(),
        nombre = "Carlitos",
        apellidos = "Cabrera Fosado",
        genero = Genero.MASCULINO,
        roles = [Role.ADMIN],
    ),
    Usuario(
        id=uuid4(),
        nombre = "Daniela",
        apellidos = "León Jimenez",
        genero = Genero.FEMENINO,
        roles = [Role.USER],
    ),
    Usuario(
        id = uuid4(),
        nombre = "Tania",
        apellidos = "Marquez Cabrera",
        genero = Genero.FEMENINO,
        roles = [Role.ADMIN],
    ),
    Usuario(
        id = uuid4(),
        nombre = "Abril",
        apellidos = "Guzman Pazos",
        genero = Genero.FEMENINO,
        roles = [Role.INVITADO],
    ),
]


@app.get("/")
async def root():
    """funcion asincrona que define la ruta maestra"""
    return {"saludo":"Hola 8B IDGS hijos del tio Randolfin"}

@app.get("/api/v1/users")
async def get_users():
    """Funcion que devuelve todos los usuarios de la lista"""
    return db

@app.post("/api/v1/users")
async def create_user(user:Usuario):
    """Funcion que agrega elementos a la lista de usuarios"""
    db.append(user)
    return {"id":user.id}

@app.delete("/api/v1/users/{id_user}")
async def delete_user(id_user: UUID):
    """Funcion que elimina usuario por id"""
    for user in list(db):
        if user.id == id_user:
            db.remove(user)
            return
        raise HTTPException(status_code=404, detail=f"Error al eliminar, id {id_user} not found.")

@app.put("/api/v1/users/{id_user}")
async def update_user(user_update: UpdateUser, id_user: UUID):
    """Funcion para actualizar datos del usuario"""
    for user in list(db):
        if user.id == id_user:
            if user_update.nombre is not None:
                user.nombre = user_update.nombre
            if user_update.apellidos is not None:
                user.apellidos = user_update.apellidos
            if user_update.roles is not None:
                user.roles = user_update.roles
            return user.id
        raise HTTPException(status_code=404, detail=f"Error al actualizar, id {id_user} not found.")
