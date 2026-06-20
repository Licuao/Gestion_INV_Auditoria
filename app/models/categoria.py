"""
Modelo: Categoria
Agrupa productos para facilitar la clasificación y reportería.
"""

from datetime import datetime
from app import db


class Categoria(db.Model):
    __tablename__ = "categorias"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), unique=True, nullable=False)
    descripcion = db.Column(db.String(255), nullable=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)

    # Una categoría tiene muchos productos. No se permite eliminar
    # una categoría si tiene productos asociados (regla validada en el servicio).
    productos = db.relationship("Producto", backref="categoria", lazy=True)

    def __repr__(self):
        return f"<Categoria {self.nombre}>"
