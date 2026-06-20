"""
Aplicación: Sistema de Gestión de Inventario y Movimientos en Bodega
Autor: Proyecto académico - Ingeniería en Informática
Descripción: Factory de la aplicación Flask, configuración de extensiones
             y registro de blueprints (rutas).
"""

import os
import secrets
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Instancias globales de extensiones (se inicializan con init_app en create_app)
db = SQLAlchemy()
login_manager = LoginManager()

BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))


def create_app(config_object=None):
    """
    Application Factory Pattern.
    Permite crear múltiples instancias de la app (útil para testing)
    y mantiene la configuración desacoplada del código de inicialización.
    """
    app = Flask(__name__)

    # --- Configuración ---
    # SECRET_KEY: en producción debe definirse como variable de entorno.
    # Si no existe, se genera una clave aleatoria en cada arranque (no persiste
    # entre reinicios, lo que invalida sesiones activas, pero es seguro por defecto
    # y evita depender de un valor hardcodeado en el código fuente).
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
    db_path = os.path.join(BASE_DIR, "app", "database", "inventario.db")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL", f"sqlite:///{db_path}"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["STOCK_BAJO_DEFECTO"] = 5  # referencia visual, el real es por producto
    app.config["DEBUG"] = os.environ.get("FLASK_DEBUG", "0") == "1"

    if config_object:
        app.config.from_object(config_object)

    # --- Inicializar extensiones ---
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Debes iniciar sesión para acceder a esta página."
    login_manager.login_message_category = "warning"

    # --- Importar modelos para que SQLAlchemy los registre ---
    from app.models import usuario, categoria, producto, movimiento  # noqa: F401

    @login_manager.user_loader
    def load_user(user_id):
        from app.models.usuario import Usuario
        return Usuario.query.get(int(user_id))

    # --- Registrar Blueprints (rutas) ---
    from app.routes.auth_routes import auth_bp
    from app.routes.dashboard_routes import dashboard_bp
    from app.routes.producto_routes import producto_bp
    from app.routes.categoria_routes import categoria_bp
    from app.routes.movimiento_routes import movimiento_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(producto_bp)
    app.register_blueprint(categoria_bp)
    app.register_blueprint(movimiento_bp)

    # --- Filtros Jinja personalizados ---
    @app.template_filter("clp")
    def formato_clp(valor):
        """Formatea un número como moneda chilena (CLP), ej: 1234 -> $1.234"""
        try:
            return "$" + f"{int(valor):,}".replace(",", ".")
        except (ValueError, TypeError):
            return valor

    # --- Crear tablas y datos iniciales si no existen ---
    with app.app_context():
        db.create_all()
        from app.services.seed_service import poblar_datos_iniciales
        poblar_datos_iniciales(db)

    return app
