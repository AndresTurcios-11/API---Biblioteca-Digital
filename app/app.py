from fastapi import FastAPI, Depends, HTTPException, Query, Header, Security
from fastapi.security import APIKeyHeader
from sqlalchemy.orm import Session
from .database import get_db
from . import schemas, crud, models

# ---------------------------
# TOKEN DE SEGURIDAD SIMPLE
# ---------------------------
API_TOKEN = "RtYuI1357OpAs"

# Esquema de seguridad para OpenAPI (aparecerá el candado en /docs)
api_key_scheme = APIKeyHeader(name="X-API-KEY", auto_error=False)


def get_current_user(api_key: str = Security(api_key_scheme)):
    """Valida un token muy simple enviado en la cabecera X-API-KEY."""
    if not api_key or api_key != API_TOKEN:
        raise HTTPException(status_code=401, detail="Token inválido")
    return True


# Aplicamos el token de seguridad como dependencia global para que aparezca en OpenAPI
app = FastAPI(
    title="Biblioteca API",
    version="1.0.0",
    dependencies=[Security(get_current_user)],
)

# ---------------- ROOT ----------------
@app.get("/", tags=["root"])
def root():
    return {"message": "API lista. Visita /docs para probar."}

# ---------------- ITEMS ----------------
@app.get("/items", response_model=list[schemas.ItemOut], tags=["items"])
def list_items(skip: int = Query(0, ge=0), limit: int = Query(50, ge=1, le=200), db: Session = Depends(get_db)):
    return crud.list_items(db, skip=skip, limit=limit)

@app.get("/items/{item_id}", response_model=schemas.ItemOut, tags=["items"])
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return item

@app.post("/items", response_model=schemas.ItemOut, status_code=201, tags=["items"])
def create_item(body: schemas.ItemCreate, db: Session = Depends(get_db)):
    item = crud.create_item(db, body)
    return item

@app.put("/items/{item_id}", response_model=schemas.ItemOut, tags=["items"])
def update_item(item_id: int, body: schemas.ItemUpdate, db: Session = Depends(get_db)):
    item = crud.get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    return crud.update_item(db, item, body)

@app.delete("/items/{item_id}", status_code=204, tags=["items"])
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item no encontrado")
    crud.delete_item(db, item)
    return None

# ---------------- USUARIOS ----------------
@app.get("/usuarios", response_model=list[schemas.UsuarioOut], tags=["Usuarios"])
def list_usuarios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_generic(db, models.Usuario, skip, limit)

@app.get("/usuarios/{usuario_id}", response_model=schemas.UsuarioOut, tags=["Usuarios"])
def get_usuario(usuario_id: int, db: Session = Depends(get_db)):
    usuario = crud.get_generic(db, models.Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

@app.post("/usuarios", response_model=schemas.UsuarioOut, tags=["Usuarios"])
def create_usuario(body: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return crud.create_generic(db, models.Usuario, body)

@app.put("/usuarios/{usuario_id}", response_model=schemas.UsuarioOut, tags=["Usuarios"])
def update_usuario(usuario_id: int, body: schemas.UsuarioUpdate, db: Session = Depends(get_db)):
    usuario = crud.get_generic(db, models.Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return crud.update_generic(db, usuario, body)

@app.delete("/usuarios/{usuario_id}", status_code=204, tags=["Usuarios"])
def delete_usuario(usuario_id: int, db: Session = Depends(get_db)):
    usuario = crud.get_generic(db, models.Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    crud.delete_generic(db, usuario)
    return None

# ---------------- Categorias ----------------
@app.get("/categorias", response_model=list[schemas.CategoriaOut], tags=["Categorías"])
def list_categorias(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_generic(db, models.Categoria, skip, limit)

@app.get("/categorias/{categoria_id}", response_model=schemas.CategoriaOut, tags=["Categorías"])
def get_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = crud.get_generic(db, models.Categoria, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria

@app.post("/categorias", response_model=schemas.CategoriaOut, tags=["Categorías"])
def create_categoria(body: schemas.CategoriaCreate, db: Session = Depends(get_db)):
    return crud.create_generic(db, models.Categoria, body)

@app.put("/categorias/{categoria_id}", response_model=schemas.CategoriaOut, tags=["Categorías"])
def update_categoria(categoria_id: int, body: schemas.CategoriaUpdate, db: Session = Depends(get_db)):
    categoria = crud.get_generic(db, models.Categoria, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return crud.update_generic(db, categoria, body)

@app.delete("/categorias/{categoria_id}", status_code=204, tags=["Categorías"])
def delete_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = crud.get_generic(db, models.Categoria, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    crud.delete_generic(db, categoria)
    return None

# ---------------- Autores ----------------
@app.get("/autores", response_model=list[schemas.AutorOut], tags=["Autores"])
def list_autores(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_generic(db, models.Autor, skip, limit)

@app.get("/autores/{autor_id}", response_model=schemas.AutorOut, tags=["Autores"])
def get_autor(autor_id: int, db: Session = Depends(get_db)):
    autor = crud.get_generic(db, models.Autor, autor_id)
    if not autor:
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    return autor

@app.post("/autores", response_model=schemas.AutorOut, tags=["Autores"])
def create_autor(body: schemas.AutorCreate, db: Session = Depends(get_db)):
    return crud.create_generic(db, models.Autor, body)

@app.put("/autores/{autor_id}", response_model=schemas.AutorOut, tags=["Autores"])
def update_autor(autor_id: int, body: schemas.AutorUpdate, db: Session = Depends(get_db)):
    autor = crud.get_generic(db, models.Autor, autor_id)
    if not autor:
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    return crud.update_generic(db, autor, body)

@app.delete("/autores/{autor_id}", status_code=204, tags=["Autores"])
def delete_autor(autor_id: int, db: Session = Depends(get_db)):
    autor = crud.get_generic(db, models.Autor, autor_id)
    if not autor:
        raise HTTPException(status_code=404, detail="Autor no encontrado")
    crud.delete_generic(db, autor)
    return None

# ---------------- Libros ----------------
@app.get("/libros", response_model=list[schemas.LibroOut], tags=["Libros"])
def list_libros(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_generic(db, models.Libro, skip, limit)

@app.get("/libros/{libro_id}", response_model=schemas.LibroOut, tags=["Libros"])
def get_libro(libro_id: int, db: Session = Depends(get_db)):
    libro = crud.get_generic(db, models.Libro, libro_id)
    if not libro:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return libro

@app.post("/libros", response_model=schemas.LibroOut, tags=["Libros"])
def create_libro(body: schemas.LibroCreate, db: Session = Depends(get_db)):
    return crud.create_generic(db, models.Libro, body)

@app.put("/libros/{libro_id}", response_model=schemas.LibroOut, tags=["Libros"])
def update_libro(libro_id: int, body: schemas.LibroUpdate, db: Session = Depends(get_db)):
    libro = crud.get_generic(db, models.Libro, libro_id)
    if not libro:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    return crud.update_generic(db, libro, body)

@app.delete("/libros/{libro_id}", status_code=204, tags=["Libros"])
def delete_libro(libro_id: int, db: Session = Depends(get_db)):
    libro = crud.get_generic(db, models.Libro, libro_id)
    if not libro:
        raise HTTPException(status_code=404, detail="Libro no encontrado")
    crud.delete_generic(db, libro)
    return None

# ---------------- Libro_Autores ----------------
@app.get("/libro_autores", response_model=list[schemas.LibroAutorOut], tags=["libro_autores"])
def list_libro_autores(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_libros_autores(db, skip, limit)

@app.get("/libro_autores/{relacion_id}", response_model=schemas.LibroAutorOut, tags=["libro_autores"])
def get_libro_autor(relacion_id: int, db: Session = Depends(get_db)):
    relacion = crud.get_libro_autor(db, relacion_id)
    if not relacion:
        raise HTTPException(status_code=404, detail="Relación no encontrada")
    return relacion

@app.post("/libro_autores", response_model=schemas.LibroAutorOut, tags=["libro_autores"])
def create_libro_autor(body: schemas.LibroAutorCreate, db: Session = Depends(get_db)):
    return crud.create_libro_autor(db, body.libro_id, body.autor_id)

@app.put("/libro_autores/{relacion_id}", response_model=schemas.LibroAutorOut, tags=["libro_autores"])
def update_libro_autor(relacion_id: int, body: schemas.LibroAutorUpdate, db: Session = Depends(get_db)):
    relacion = crud.get_libro_autor(db, relacion_id)
    if not relacion:
        raise HTTPException(status_code=404, detail="Relación no encontrada")
    return crud.update_libro_autor(db, relacion, body.libro_id, body.autor_id)

@app.delete("/libro_autores/{relacion_id}", status_code=204, tags=["libro_autores"])
def delete_libro_autor(relacion_id: int, db: Session = Depends(get_db)):
    relacion = crud.get_libro_autor(db, relacion_id)
    if not relacion:
        raise HTTPException(status_code=404, detail="Relación no encontrada")
    crud.delete_libro_autor(db, relacion)
    return None

# ---------------- Ejemplares ----------------
@app.get("/ejemplares", response_model=list[schemas.EjemplarOut], tags=["Ejemplares"])
def list_ejemplares(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_generic(db, models.Ejemplar, skip, limit)

@app.get("/ejemplares/{ejemplar_id}", response_model=schemas.EjemplarOut, tags=["Ejemplares"])
def get_ejemplar(ejemplar_id: int, db: Session = Depends(get_db)):
    ejemplar = crud.get_generic(db, models.Ejemplar, ejemplar_id)
    if not ejemplar:
        raise HTTPException(status_code=404, detail="Ejemplar no encontrado")
    return ejemplar

@app.post("/ejemplares", response_model=schemas.EjemplarOut, tags=["Ejemplares"])
def create_ejemplar(body: schemas.EjemplarCreate, db: Session = Depends(get_db)):
    return crud.create_generic(db, models.Ejemplar, body)

@app.put("/ejemplares/{ejemplar_id}", response_model=schemas.EjemplarOut, tags=["Ejemplares"])
def update_ejemplar(ejemplar_id: int, body: schemas.EjemplarUpdate, db: Session = Depends(get_db)):
    ejemplar = crud.get_generic(db, models.Ejemplar, ejemplar_id)
    if not ejemplar:
        raise HTTPException(status_code=404, detail="Ejemplar no encontrado")
    return crud.update_generic(db, ejemplar, body)

@app.delete("/ejemplares/{ejemplar_id}", status_code=204, tags=["Ejemplares"])
def delete_ejemplar(ejemplar_id: int, db: Session = Depends(get_db)):
    ejemplar = crud.get_generic(db, models.Ejemplar, ejemplar_id)
    if not ejemplar:
        raise HTTPException(status_code=404, detail="Ejemplar no encontrado")
    crud.delete_generic(db, ejemplar)
    return None

# ---------------- Prestamos ----------------
@app.get("/prestamos", response_model=list[schemas.PrestamoOut], tags=["Préstamos"])
def list_prestamos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_generic(db, models.Prestamo, skip, limit)

@app.get("/prestamos/{prestamo_id}", response_model=schemas.PrestamoOut, tags=["Préstamos"])
def get_prestamo(prestamo_id: int, db: Session = Depends(get_db)):
    prestamo = crud.get_generic(db, models.Prestamo, prestamo_id)
    if not prestamo:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")
    return prestamo

@app.post("/prestamos", response_model=schemas.PrestamoOut, tags=["Préstamos"])
def create_prestamo(body: schemas.PrestamoCreate, db: Session = Depends(get_db)):
    return crud.create_generic(db, models.Prestamo, body)

@app.put("/prestamos/{prestamo_id}", response_model=schemas.PrestamoOut, tags=["Préstamos"])
def update_prestamo(prestamo_id: int, body: schemas.PrestamoUpdate, db: Session = Depends(get_db)):
    prestamo = crud.get_generic(db, models.Prestamo, prestamo_id)
    if not prestamo:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")
    return crud.update_generic(db, prestamo, body)

@app.delete("/prestamos/{prestamo_id}", status_code=204, tags=["Préstamos"])
def delete_prestamo(prestamo_id: int, db: Session = Depends(get_db)):
    prestamo = crud.get_generic(db, models.Prestamo, prestamo_id)
    if not prestamo:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")
    crud.delete_generic(db, prestamo)
    return None

# ---------------- Reseñas ----------------
@app.get("/resenas", response_model=list[schemas.ResenaOut], tags=["Reseñas"])
def list_resenas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_generic(db, models.Resena, skip, limit)

@app.get("/resenas/{resena_id}", response_model=schemas.ResenaOut, tags=["Reseñas"])
def get_resena(resena_id: int, db: Session = Depends(get_db)):
    resena = crud.get_generic(db, models.Resena, resena_id)
    if not resena:
        raise HTTPException(status_code=404, detail="Reseña no encontrada")
    return resena

@app.post("/resenas", response_model=schemas.ResenaOut, tags=["Reseñas"])
def create_resena(body: schemas.ResenaCreate, db: Session = Depends(get_db)):
    return crud.create_generic(db, models.Resena, body)

@app.put("/resenas/{resena_id}", response_model=schemas.ResenaOut, tags=["Reseñas"])
def update_resena(resena_id: int, body: schemas.ResenaUpdate, db: Session = Depends(get_db)):
    resena = crud.get_generic(db, models.Resena, resena_id)
    if not resena:
        raise HTTPException(status_code=404, detail="Reseña no encontrada")
    return crud.update_generic(db, resena, body)

@app.delete("/resenas/{resena_id}", status_code=204, tags=["Reseñas"])
def delete_resena(resena_id: int, db: Session = Depends(get_db)):
    resena = crud.get_generic(db, models.Resena, resena_id)
    if not resena:
        raise HTTPException(status_code=404, detail="Reseña no encontrada")
    crud.delete_generic(db, resena)
    return None