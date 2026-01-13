from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=60)
    price: float = Field(..., ge=0)
    description: Optional[str] = None

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    pass

class ItemOut(ItemBase):
    id: int

    model_config = {
        "from_attributes": True  # Permite convertir desde ORM
    }

#---- Usuarios ----
class UsuarioBase(BaseModel):
    nombre: str
    email: str

class UsuarioCreate(UsuarioBase):
    password: str

class UsuarioUpdate(UsuarioBase):
    password: Optional[str] = None

class UsuarioOut(UsuarioBase):
    id: int
    class Config:
        orm_mode = True

#---- Categorias ----
class CategoriaBase(BaseModel):
    nombre: str

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaUpdate(CategoriaBase):
    pass

class CategoriaOut(CategoriaBase):
    id: int
    class Config:
        orm_mode = True

#---- Autores ----
class AutorBase(BaseModel):
    nombre: str

class AutorCreate(AutorBase):
    pass

class AutorUpdate(AutorBase):
    pass

class AutorOut(AutorBase):
    id: int
    class Config:
        orm_mode = True

#---- Libros ----
class LibroBase(BaseModel):
    titulo: str
    categoria_id: int
    descripcion: Optional[str] = None

class LibroCreate(LibroBase):
    pass

class LibroUpdate(LibroBase):
    pass

class LibroOut(LibroBase):
    id: int
    class Config:
        orm_mode = True
        
#---- Libro_Autores ----
class LibroAutorBase(BaseModel):
    libro_id: int
    autor_id: int

class LibroAutorCreate(LibroAutorBase):
    pass

class LibroAutorUpdate(LibroAutorBase):
    pass

class LibroAutorOut(LibroAutorBase):
    id: int

    class Config:
        orm_mode = True

#---- Ejemplares ----
class EjemplarBase(BaseModel):
    libro_id: int
    estado: Optional[str] = "Disponible"

class EjemplarCreate(EjemplarBase):
    pass

class EjemplarUpdate(EjemplarBase):
    pass

class EjemplarOut(EjemplarBase):
    id: int
    class Config:
        orm_mode = True

#---- Prestamos ----
class PrestamoBase(BaseModel):
    usuario_id: int
    ejemplar_id: int
    fecha_devolucion: Optional[datetime] = None

class PrestamoCreate(PrestamoBase):
    pass

class PrestamoUpdate(PrestamoBase):
    pass

class PrestamoOut(PrestamoBase):
    id: int
    fecha_prestamo: datetime
    class Config:
        orm_mode = True

#---- Reseñas ----
class ResenaBase(BaseModel):
    libro_id: int
    usuario_id: int
    calificacion: int
    comentario: Optional[str] = None

class ResenaCreate(ResenaBase):
    pass

class ResenaUpdate(ResenaBase):
    pass

class ResenaOut(ResenaBase):
    id: int
    class Config:
        orm_mode = True