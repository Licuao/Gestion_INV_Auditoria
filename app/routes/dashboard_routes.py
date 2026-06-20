"""
Rutas: Dashboard
Vista principal con indicadores clave del inventario.
"""

from flask import Blueprint, render_template
from flask_login import login_required

from app.models.producto import Producto
from app.models.categoria import Categoria
from app.models.movimiento import Movimiento

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/")
@dashboard_bp.route("/dashboard")
@login_required
def index():
    total_productos = Producto.query.filter_by(activo=True).count()
    total_categorias = Categoria.query.count()

    productos_stock_bajo = [
        p for p in Producto.query.filter_by(activo=True).all() if p.stock_bajo
    ]

    ultimos_movimientos = (
        Movimiento.query.order_by(Movimiento.fecha.desc()).limit(8).all()
    )

    return render_template(
        "dashboard/index.html",
        total_productos=total_productos,
        total_categorias=total_categorias,
        productos_stock_bajo=productos_stock_bajo,
        ultimos_movimientos=ultimos_movimientos,
    )
