from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models, schemas
from datetime import datetime


def _to_dict(data):
    """Compatibilidad Pydantic v1/v2: usa model_dump() si existe, si no dict()."""
    if hasattr(data, "model_dump"):
        return data.model_dump()
    return data.dict()


def get_item(db: Session, item_id: int) -> models.Item | None:
    return db.get(models.Item, item_id)

def list_items(db: Session, skip: int = 0, limit: int = 100) -> list[models.Item]:
    stmt = select(models.Item).offset(skip).limit(limit)
    return list(db.execute(stmt).scalars())

def create_item(db: Session, data: schemas.ItemCreate) -> models.Item:
    item = models.Item(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def update_item(db: Session, item: models.Item, data: schemas.ItemUpdate) -> models.Item:
    for k, v in data.model_dump().items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    return item

def delete_item(db: Session, item: models.Item) -> None:
    db.delete(item)
    db.commit()


# -------- Funciones genéricas usadas por app.py --------

def get_generic(db: Session, model, obj_id: int):
    return db.get(model, obj_id)


def list_generic(db: Session, model, skip: int = 0, limit: int = 100):
    return db.query(model).offset(skip).limit(limit).all()


def create_generic(db: Session, model, data):
    obj = model(**_to_dict(data))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update_generic(db: Session, obj, data):
    data_dict = _to_dict(data)
    for k, v in data_dict.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


def delete_generic(db: Session, obj):
    db.delete(obj)
    db.commit()


# -------- Usuarios --------
def get_usuario(db: Session, usuario_id: int):
    return db.get(models.Usuario, usuario_id)

def list_usuarios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Usuario).offset(skip).limit(limit).all()

def create_usuario(db: Session, data: schemas.UsuarioCreate):
    usuario = models.Usuario(**data.dict())
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario

def update_usuario(db: Session, usuario: models.Usuario, data: schemas.UsuarioUpdate):
    for k, v in data.dict(exclude_unset=True).items():
        setattr(usuario, k, v)
    db.commit()
    db.refresh(usuario)
    return usuario

def delete_usuario(db: Session, usuario: models.Usuario):
    db.delete(usuario)
    db.commit()
    
# -------- Categorias --------
def get_categoria(db: Session, categoria_id: int):
    return db.get(models.Categoria, categoria_id)

def list_categorias(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Categoria).offset(skip).limit(limit).all()

def create_categoria(db: Session, data: schemas.CategoriaCreate):
    categoria = models.Categoria(**data.dict())
    db.add(categoria)
    db.commit()
    db.refresh(categoria)
    return categoria

def update_categoria(db: Session, categoria: models.Categoria, data: schemas.CategoriaUpdate):
    for k, v in data.dict(exclude_unset=True).items():
        setattr(categoria, k, v)
    db.commit()
    db.refresh(categoria)
    return categoria

def delete_categoria(db: Session, categoria: models.Categoria):
    db.delete(categoria)
    db.commit()
    
# -------- Autores --------
def get_autor(db: Session, autor_id: int):
    return db.get(models.Autor, autor_id)

def list_autores(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Autor).offset(skip).limit(limit).all()

def create_autor(db: Session, data: schemas.AutorCreate):
    autor = models.Autor(**data.dict())
    db.add(autor)
    db.commit()
    db.refresh(autor)
    return autor

def update_autor(db: Session, autor: models.Autor, data: schemas.AutorUpdate):
    for k, v in data.dict(exclude_unset=True).items():
        setattr(autor, k, v)
    db.commit()
    db.refresh(autor)
    return autor

def delete_autor(db: Session, autor: models.Autor):
    db.delete(autor)
    db.commit()
    
# -------- Libros --------
def get_libro(db: Session, libro_id: int):
    return db.get(models.Libro, libro_id)

def list_libros(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Libro).offset(skip).limit(limit).all()

def create_libro(db: Session, data: schemas.LibroCreate):
    libro = models.Libro(**data.dict())
    db.add(libro)
    db.commit()
    db.refresh(libro)
    return libro

def update_libro(db: Session, libro: models.Libro, data: schemas.LibroUpdate):
    for k, v in data.dict(exclude_unset=True).items():
        setattr(libro, k, v)
    db.commit()
    db.refresh(libro)
    return libro

def delete_libro(db: Session, libro: models.Libro):
    db.delete(libro)
    db.commit()
    
# -------- Libros_Autores --------
def get_libro_autor(db: Session, id: int):
    return db.get(models.LibroAutor, id)

def list_libros_autores(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.LibroAutor).offset(skip).limit(limit).all()

def create_libro_autor(db: Session, libro_id: int, autor_id: int):
    la = models.LibroAutor(libro_id=libro_id, autor_id=autor_id)
    db.add(la)
    db.commit()
    db.refresh(la)
    return la

def update_libro_autor(db: Session, la: models.LibroAutor, libro_id: int, autor_id: int):
    la.libro_id = libro_id
    la.autor_id = autor_id
    db.commit()
    db.refresh(la)
    return la

def delete_libro_autor(db: Session, la: models.LibroAutor):
    db.delete(la)
    db.commit()
    
# -------- Ejemplares --------
def get_ejemplar(db: Session, ejemplar_id: int):
    return db.get(models.Ejemplar, ejemplar_id)

def list_ejemplares(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Ejemplar).offset(skip).limit(limit).all()

def create_ejemplar(db: Session, data: schemas.EjemplarCreate):
    ejemplar = models.Ejemplar(**data.dict())
    db.add(ejemplar)
    db.commit()
    db.refresh(ejemplar)
    return ejemplar

def update_ejemplar(db: Session, ejemplar: models.Ejemplar, data: schemas.EjemplarUpdate):
    for k, v in data.dict(exclude_unset=True).items():
        setattr(ejemplar, k, v)
    db.commit()
    db.refresh(ejemplar)
    return ejemplar

def delete_ejemplar(db: Session, ejemplar: models.Ejemplar):
    db.delete(ejemplar)
    db.commit()
    
# -------- Prestamos --------
def get_prestamo(db: Session, prestamo_id: int):
    return db.get(models.Prestamo, prestamo_id)

def list_prestamos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Prestamo).offset(skip).limit(limit).all()

def create_prestamo(db: Session, data: schemas.PrestamoCreate):
    prestamo = models.Prestamo(**data.dict(), fecha_prestamo=datetime.utcnow())
    db.add(prestamo)
    db.commit()
    db.refresh(prestamo)
    return prestamo

def update_prestamo(db: Session, prestamo: models.Prestamo, data: schemas.PrestamoUpdate):
    for k, v in data.dict(exclude_unset=True).items():
        setattr(prestamo, k, v)
    db.commit()
    db.refresh(prestamo)
    return prestamo

def delete_prestamo(db: Session, prestamo: models.Prestamo):
    db.delete(prestamo)
    db.commit()
    
# -------- Reseñas --------
def get_resena(db: Session, resena_id: int):
    return db.get(models.Resena, resena_id)

def list_resenas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Resena).offset(skip).limit(limit).all()

def create_resena(db: Session, data: schemas.ResenaCreate):
    resena = models.Resena(**data.dict())
    db.add(resena)
    db.commit()
    db.refresh(resena)
    return resena

def update_resena(db: Session, resena: models.Resena, data: schemas.ResenaUpdate):
    for k, v in data.dict(exclude_unset=True).items():
        setattr(resena, k, v)
    db.commit()
    db.refresh(resena)
    return resena

def delete_resena(db: Session, resena: models.Resena):
    db.delete(resena)
    db.commit()