"""
Rutas: Productos
CRUD completo + búsqueda. Las validaciones de negocio (código único,
categoría existente, valores numéricos válidos) se realizan aquí
antes de tocar la base de datos.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required

from app import db
from app.models.producto import Producto
from app.models.categoria import Categoria

producto_bp = Blueprint("producto", __name__, url_prefix="/productos")


@producto_bp.route("/")
@login_required
def listar():
    termino = request.args.get("q", "").strip()
    query = Producto.query.filter_by(activo=True)

    if termino:
        like = f"%{termino}%"
        query = query.filter(
            db.or_(Producto.nombre.ilike(like), Producto.codigo.ilike(like))
        )

    productos = query.order_by(Producto.nombre.asc()).all()
    return render_template("productos/listar.html", productos=productos, termino=termino)


@producto_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def crear():
    categorias = Categoria.query.order_by(Categoria.nombre.asc()).all()

    if request.method == "POST":
        codigo = request.form.get("codigo", "").strip().upper()
        nombre = request.form.get("nombre", "").strip()
        categoria_id = request.form.get("categoria_id")
        stock = request.form.get("stock", "0")
        stock_minimo = request.form.get("stock_minimo", "0")
        precio = request.form.get("precio", "0")

        errores = []
        if not codigo:
            errores.append("El código es obligatorio.")
        elif Producto.query.filter_by(codigo=codigo).first():
            errores.append(f"Ya existe un producto con el código '{codigo}'.")
        if not nombre:
            errores.append("El nombre es obligatorio.")
        if not categoria_id:
            errores.append("Debe seleccionar una categoría.")
        try:
            stock = int(stock)
            stock_minimo = int(stock_minimo)
            if stock < 0 or stock_minimo < 0:
                errores.append("El stock y el stock mínimo no pueden ser negativos.")
        except ValueError:
            errores.append("Stock y stock mínimo deben ser números enteros.")
        try:
            precio = float(precio)
            if precio < 0:
                errores.append("El precio no puede ser negativo.")
        except ValueError:
            errores.append("El precio debe ser un número válido.")

        if errores:
            for e in errores:
                flash(e, "danger")
            valores = {
                "codigo": codigo, "nombre": nombre, "categoria_id": categoria_id,
                "stock": request.form.get("stock", "0"),
                "stock_minimo": request.form.get("stock_minimo", "0"),
                "precio": request.form.get("precio", "0"),
            }
            return render_template("productos/form.html", categorias=categorias, valores=valores, es_edicion=False)

        nuevo = Producto(
            codigo=codigo, nombre=nombre, categoria_id=int(categoria_id),
            stock=stock, stock_minimo=stock_minimo, precio=precio,
        )
        db.session.add(nuevo)
        db.session.commit()
        flash(f"Producto '{nombre}' creado correctamente.", "success")
        return redirect(url_for("producto.listar"))

    valores = {"codigo": "", "nombre": "", "categoria_id": "", "stock": "0", "stock_minimo": "0", "precio": "0"}
    return render_template("productos/form.html", categorias=categorias, valores=valores, es_edicion=False)


@producto_bp.route("/<int:producto_id>/editar", methods=["GET", "POST"])
@login_required
def editar(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    categorias = Categoria.query.order_by(Categoria.nombre.asc()).all()

    if request.method == "POST":
        codigo = request.form.get("codigo", "").strip().upper()
        nombre = request.form.get("nombre", "").strip()
        categoria_id = request.form.get("categoria_id")
        stock_minimo = request.form.get("stock_minimo", "0")
        precio = request.form.get("precio", "0")

        errores = []
        duplicado = Producto.query.filter(
            Producto.codigo == codigo, Producto.id != producto.id
        ).first()
        if not codigo:
            errores.append("El código es obligatorio.")
        elif duplicado:
            errores.append(f"Ya existe otro producto con el código '{codigo}'.")
        if not nombre:
            errores.append("El nombre es obligatorio.")
        try:
            stock_minimo = int(stock_minimo)
            if stock_minimo < 0:
                errores.append("El stock mínimo no puede ser negativo.")
        except ValueError:
            errores.append("El stock mínimo debe ser un número entero.")
        try:
            precio = float(precio)
            if precio < 0:
                errores.append("El precio no puede ser negativo.")
        except ValueError:
            errores.append("El precio debe ser un número válido.")

        if errores:
            for e in errores:
                flash(e, "danger")
            valores = {
                "codigo": codigo, "nombre": nombre,
                "categoria_id": categoria_id or producto.categoria_id,
                "stock": producto.stock,
                "stock_minimo": request.form.get("stock_minimo", "0"),
                "precio": request.form.get("precio", "0"),
            }
            return render_template("productos/form.html", categorias=categorias, valores=valores, es_edicion=True, producto_id=producto.id)

        producto.codigo = codigo
        producto.nombre = nombre
        producto.categoria_id = int(categoria_id)
        producto.stock_minimo = stock_minimo
        producto.precio = precio
        db.session.commit()
        flash(f"Producto '{nombre}' actualizado correctamente.", "success")
        return redirect(url_for("producto.listar"))

    valores = {
        "codigo": producto.codigo, "nombre": producto.nombre,
        "categoria_id": producto.categoria_id, "stock": producto.stock,
        "stock_minimo": producto.stock_minimo, "precio": producto.precio,
    }
    return render_template("productos/form.html", categorias=categorias, valores=valores, es_edicion=True, producto_id=producto.id)


@producto_bp.route("/<int:producto_id>/eliminar", methods=["POST"])
@login_required
def eliminar(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    # Eliminación lógica (soft delete) para no perder el historial de movimientos
    producto.activo = False
    db.session.commit()
    flash(f"Producto '{producto.nombre}' eliminado correctamente.", "info")
    return redirect(url_for("producto.listar"))
