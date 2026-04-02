from fastapi import FastAPI, HTTPException, Depends
from sqlmodel import SQLModel, Field, Session, select
from typing import List, Optional

# Importamos la configuración de tu db.py
from db import crear_tablas, obtener_sesion

app = FastAPI(title="API Usuarios y Libros")

# Esto crea las tablas en AWS RDS cuando inicias la API
@app.on_event("startup")
def on_startup():
    crear_tablas()

# --- MODELOS (Ahora son tablas de la Base de Datos) ---

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str
    email: str

class Libro(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    titulo: str
    autor: str
    usuario_id: int


# --- CRUD DE USUARIOS ---

# Create
@app.post("/usuarios/", response_model=Usuario)
def crear_usuario(usuario: Usuario, session: Session = Depends(obtener_sesion)):
    session.add(usuario)
    session.commit()
    session.refresh(usuario) # Actualiza el objeto con el ID generado en la BD
    return usuario

# Read
@app.get("/usuarios/", response_model=List[Usuario])
def leer_usuarios(session: Session = Depends(obtener_sesion)):
    usuarios = session.exec(select(Usuario)).all()
    return usuarios

# Update
@app.put("/usuarios/{usuario_id}", response_model=Usuario)
def actualizar_usuario(usuario_id: int, usuario_actualizado: Usuario, session: Session = Depends(obtener_sesion)):
    usuario_db = session.get(Usuario, usuario_id)
    if not usuario_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    usuario_db.nombre = usuario_actualizado.nombre
    usuario_db.email = usuario_actualizado.email
    
    session.add(usuario_db)
    session.commit()
    session.refresh(usuario_db)
    return usuario_db

# Delete
@app.delete("/usuarios/{usuario_id}")
def eliminar_usuario(usuario_id: int, session: Session = Depends(obtener_sesion)):
    usuario_db = session.get(Usuario, usuario_id)
    if not usuario_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    session.delete(usuario_db)
    session.commit()
    return {"mensaje": "Usuario eliminado"}


# --- CRUD DE LIBROS ---

# Create
@app.post("/libros/", response_model=Libro)
def crear_libro(libro: Libro, session: Session = Depends(obtener_sesion)):
    session.add(libro)
    session.commit()
    session.refresh(libro)
    return libro

# Read
@app.get("/libros/", response_model=List[Libro])
def leer_libros(session: Session = Depends(obtener_sesion)):
    libros = session.exec(select(Libro)).all()
    return libros

# Update
@app.put("/libros/{libro_id}", response_model=Libro)
def actualizar_libro(libro_id: int, libro_actualizado: Libro, session: Session = Depends(obtener_sesion)):
    libro_db = session.get(Libro, libro_id)
    if not libro_db:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    
    libro_db.titulo = libro_actualizado.titulo
    libro_db.autor = libro_actualizado.autor
    libro_db.usuario_id = libro_actualizado.usuario_id
    
    session.add(libro_db)
    session.commit()
    session.refresh(libro_db)
    return libro_db

# Delete
@app.delete("/libros/{libro_id}")
def eliminar_libro(libro_id: int, session: Session = Depends(obtener_sesion)):
    libro_db = session.get(Libro, libro_id)
    if not libro_db:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    
    session.delete(libro_db)
    session.commit()
    return {"mensaje": "Libro eliminado"}