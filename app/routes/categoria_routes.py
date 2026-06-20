"""
Rutas: Categorías
CRUD completo. No se permite eliminar una categoría que tenga
productos asociados, para mantener la integridad referencial.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required

from app import db
from app.models.categoria import Categoria

categoria_bp = Blueprint("categoria", __name__, url_prefix="/categorias")


@categoria_bp.route("/")
@login_required
def listar():
    categorias = Categoria.query.order_by(Categoria.nombre.asc()).all()
    return render_template("categorias/listar.html", categorias=categorias)


@categoria_bp.route("/nueva", methods=["GET", "POST"])
@login_required
def crear():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        descripcion = request.form.get("descripcion", "").strip()

        if not nombre:
            flash("El nombre de la categoría es obligatorio.", "danger")
            return render_template("categorias/form.html", categoria={"nombre": nombre, "descripcion": descripcion})

        if Categoria.query.filter_by(nombre=nombre).first():
            flash(f"Ya existe una categoría llamada '{nombre}'.", "danger")
            return render_template("categorias/form.html", categoria={"nombre": nombre, "descripcion": descripcion})

        nueva = Categoria(nombre=nombre, descripcion=descripcion)
        db.session.add(nueva)
        db.session.commit()
        flash(f"Categoría '{nombre}' creada correctamente.", "success")
        return redirect(url_for("categoria.listar"))

    return render_template("categorias/form.html", categoria=None)


@categoria_bp.route("/<int:categoria_id>/editar", methods=["GET", "POST"])
@login_required
def editar(categoria_id):
    categoria = Categoria.query.get_or_404(categoria_id)

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        descripcion = request.form.get("descripcion", "").strip()

        duplicado = Categoria.query.filter(
            Categoria.nombre == nombre, Categoria.id != categoria.id
        ).first()

        if not nombre:
            flash("El nombre de la categoría es obligatorio.", "danger")
            return render_template("categorias/form.html", categoria=categoria)
        if duplicado:
            flash(f"Ya existe otra categoría llamada '{nombre}'.", "danger")
            return render_template("categorias/form.html", categoria=categoria)

        categoria.nombre = nombre
        categoria.descripcion = descripcion
        db.session.commit()
        flash(f"Categoría '{nombre}' actualizada correctamente.", "success")
        return redirect(url_for("categoria.listar"))

    return render_template("categorias/form.html", categoria=categoria)


@categoria_bp.route("/<int:categoria_id>/eliminar", methods=["POST"])
@login_required
def eliminar(categoria_id):
    categoria = Categoria.query.get_or_404(categoria_id)

    if categoria.productos:
        flash(
            f"No se puede eliminar '{categoria.nombre}': tiene "
            f"{len(categoria.productos)} producto(s) asociado(s).",
            "danger",
        )
        return redirect(url_for("categoria.listar"))

    db.session.delete(categoria)
    db.session.commit()
    flash(f"Categoría '{categoria.nombre}' eliminada correctamente.", "info")
    return redirect(url_for("categoria.listar"))
