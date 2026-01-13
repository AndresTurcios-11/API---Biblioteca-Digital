from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, Float, Text, ForeignKey, DateTime
from .database import Base
from datetime import datetime

class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(60), nullable=False, index=True)
    price: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

#---- Usuarios ----
class Usuario(Base):
    __tablename__ = "usuarios"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(100), nullable=False)

    prestamos = relationship("Prestamo", back_populates="usuario")
    
#---- Categorias ----
class Categoria(Base):
    __tablename__ = "categorias"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)

    libros = relationship("Libro", back_populates="categoria")
    
#---- Autores ----
class Autor(Base):
    __tablename__ = "autores"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)

    libros = relationship("LibroAutor", back_populates="autor")
    
#---- Libros ----
class Libro(Base):
    __tablename__ = "libros"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column(String(200), nullable=False)
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.id"))
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)

    categoria = relationship("Categoria", back_populates="libros")
    autores = relationship("LibroAutor", back_populates="libro")
    ejemplares = relationship("Ejemplar", back_populates="libro")
    resenas = relationship("Resena", back_populates="libro")
    
#---- Libros_Autores ----
class LibroAutor(Base):
    __tablename__ = "libros_autores"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    libro_id: Mapped[int] = mapped_column(ForeignKey("libros.id"))
    autor_id: Mapped[int] = mapped_column(ForeignKey("autores.id"))

    libro = relationship("Libro", back_populates="autores")
    autor = relationship("Autor", back_populates="libros")
    
#---- Ejemplares ----
class Ejemplar(Base):
    __tablename__ = "ejemplares"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    libro_id: Mapped[int] = mapped_column(ForeignKey("libros.id"))
    estado: Mapped[str] = mapped_column(String(50), default="Disponible")

    libro = relationship("Libro", back_populates="ejemplares")
    prestamos = relationship("Prestamo", back_populates="ejemplar")
    
#---- Prestamos ----
class Prestamo(Base):
    __tablename__ = "prestamos"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    ejemplar_id: Mapped[int] = mapped_column(ForeignKey("ejemplares.id"))
    fecha_prestamo: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    fecha_devolucion: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    usuario = relationship("Usuario", back_populates="prestamos")
    ejemplar = relationship("Ejemplar", back_populates="prestamos")
    
#---- Reseñas ----
class Resena(Base):
    __tablename__ = "resenas"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    libro_id: Mapped[int] = mapped_column(ForeignKey("libros.id"))
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    calificacion: Mapped[int] = mapped_column(Integer)
    comentario: Mapped[str | None] = mapped_column(Text, nullable=True)

    libro = relationship("Libro", back_populates="resenas")