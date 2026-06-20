"""
Rutas: Movimientos de Inventario
Permite registrar entradas/salidas de stock y consultar el historial.
Delega la lógica de actualización de stock al servicio
`inventario_service` para mantener las rutas simples (capa de
presentación) y la lógica de negocio centralizada y testeable.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from app.models.producto import Producto
from app.models.movimiento import Movimiento
from app.services.inventario_service import registrar_movimiento, StockInsuficienteError

movimiento_bp = Blueprint("movimiento", __name__, url_prefix="/movimientos")


@movimiento_bp.route("/")
@login_required
def listar():
    movimientos = Movimiento.query.order_by(Movimiento.fecha.desc()).all()
    return render_template("movimientos/listar.html", movimientos=movimientos)


@movimiento_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def crear():
    productos = Producto.query.filter_by(activo=True).order_by(Producto.nombre.asc()).all()

    if request.method == "POST":
        producto_id = request.form.get("producto_id")
        tipo = request.form.get("tipo", "")
        cantidad = request.form.get("cantidad", "0")
        observacion = request.form.get("observacion", "").strip()

        try:
            registrar_movimiento(
                producto_id=int(producto_id),
                usuario_id=current_user.id,
                tipo=tipo,
                cantidad=cantidad,
                observacion=observacion,
            )
            flash("Movimiento registrado correctamente y stock actualizado.", "success")
            return redirect(url_for("movimiento.listar"))
        except StockInsuficienteError as e:
            flash(str(e), "danger")
        except (ValueError, TypeError) as e:
            flash(f"Datos inválidos: {e}", "danger")

        return render_template("movimientos/form.html", productos=productos)

    return render_template("movimientos/form.html", productos=productos)
