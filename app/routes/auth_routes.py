"""
Rutas: Autenticación
Maneja el inicio de sesión, cierre de sesión y protección de rutas
mediante Flask-Login. La sesión se gestiona vía cookies firmadas
por Flask (server-side session id + SECRET_KEY).
"""

from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user

from app.models.usuario import Usuario

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    if request.method == "POST":
        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")

        usuario = Usuario.query.filter_by(correo=correo).first()

        if usuario and usuario.activo and usuario.check_password(password):
            login_user(usuario)
            flash(f"Bienvenido/a, {usuario.nombre_completo}.", "success")
            siguiente = request.args.get("next")
            return redirect(siguiente or url_for("dashboard.index"))

        flash("Correo o contraseña incorrectos.", "danger")

    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for("auth.login"))
