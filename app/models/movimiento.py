"""
Modelo: Movimiento
Registra cada entrada o salida de stock de un producto.
Es la fuente histórica/auditable de los cambios de inventario:
el stock del producto siempre debe poder reconstruirse a partir
de la suma de sus movimientos.
"""

from datetime import datetime
from app import db

TIPO_ENTRADA = "ENTRADA"
TIPO_SALIDA = "SALIDA"


class Movimiento(db.Model):
    __tablename__ = "movimientos"

    id = db.Column(db.Integer, primary_key=True)
    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    tipo = db.Column(db.String(10), nullable=False)  # ENTRADA | SALIDA
    cantidad = db.Column(db.Integer, nullable=False)
    observacion = db.Column(db.String(255), nullable=True)
    fecha = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    def __repr__(self):
        return f"<Movimiento {self.tipo} {self.cantidad} (producto={self.producto_id})>"
