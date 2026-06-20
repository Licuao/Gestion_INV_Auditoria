"""
Modelo: Usuario
Representa a las personas que pueden autenticarse en el sistema.
La contraseña NUNCA se almacena en texto plano: se guarda como hash
generado con werkzeug.security (PBKDF2-SHA256 por defecto).
"""

from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from app import db


class Usuario(db.Model, UserMixin):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre_completo = db.Column(db.String(120), nullable=False)
    correo = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    rol = db.Column(db.String(20), nullable=False, default="operador")  # admin | operador
    activo = db.Column(db.Boolean, nullable=False, default=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación con movimientos registrados por este usuario
    movimientos = db.relationship("Movimiento", backref="usuario", lazy=True)

    def set_password(self, password_plano):
        """Genera y almacena el hash seguro de la contraseña."""
        self.password_hash = generate_password_hash(password_plano)

    def check_password(self, password_plano):
        """Verifica la contraseña ingresada contra el hash almacenado."""
        return check_password_hash(self.password_hash, password_plano)

    def __repr__(self):
        return f"<Usuario {self.correo} ({self.rol})>"
