"""
Servicio: Inventario
Centraliza la lógica de negocio relacionada con el registro de
movimientos y la actualización atómica del stock de productos.
Mantener esta lógica fuera de las rutas facilita las pruebas
unitarias y evita duplicación de reglas de negocio.
"""

from app import db
from app.models.producto import Producto
from app.models.movimiento import Movimiento


class StockInsuficienteError(Exception):
    """Se lanza cuando se intenta registrar una salida mayor al stock disponible."""
    pass


def registrar_movimiento(producto_id, usuario_id, tipo, cantidad, observacion=""):
    """
    Registra un movimiento de inventario (ENTRADA o SALIDA) y actualiza
    el stock del producto de forma atómica (todo o nada).

    Lanza StockInsuficienteError si una SALIDA deja el stock en negativo.
    """
    producto = Producto.query.get(producto_id)
    if not producto:
        raise ValueError("Producto no encontrado")

    cantidad = int(cantidad)
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor a cero")

    tipo = tipo.upper().strip()
    if tipo not in ("ENTRADA", "SALIDA"):
        raise ValueError("Tipo de movimiento inválido")

    if tipo == "SALIDA" and cantidad > producto.stock:
        raise StockInsuficienteError(
            f"Stock insuficiente. Disponible: {producto.stock}, solicitado: {cantidad}"
        )

    movimiento = Movimiento(
        producto_id=producto.id,
        usuario_id=usuario_id,
        tipo=tipo,
        cantidad=cantidad,
        observacion=observacion,
    )

    if tipo == "ENTRADA":
        producto.stock += cantidad
    else:
        producto.stock -= cantidad

    db.session.add(movimiento)
    db.session.add(producto)
    db.session.commit()
    return movimiento
