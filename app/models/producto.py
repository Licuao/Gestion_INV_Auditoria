"""
Modelo: Producto
Representa cada ítem almacenado en bodega.
El stock se actualiza exclusivamente a través de Movimientos
(entradas/salidas), nunca editado directamente salvo corrección
administrativa explícita en el formulario de edición.
"""

from datetime import datetime
from app import db


class Producto(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(30), unique=True, nullable=False, index=True)
    nombre = db.Column(db.String(120), nullable=False)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"), nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
    stock_minimo = db.Column(db.Integer, nullable=False, default=5)
    precio = db.Column(db.Numeric(12, 2), nullable=False, default=0)
    activo = db.Column(db.Boolean, nullable=False, default=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    fecha_actualizacion = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    movimientos = db.relationship("Movimiento", backref="producto", lazy=True,
                                   cascade="all, delete-orphan")

    @property
    def stock_bajo(self):
        """Indica si el producto está por debajo (o igual) de su stock mínimo."""
        return self.stock <= self.stock_minimo

    def __repr__(self):
        return f"<Producto {self.codigo} - {self.nombre}>"
