"""
Punto de entrada de la aplicación.
Ejecutar con: python run.py
La aplicación quedará disponible en http://127.0.0.1:5000

En hosting gratuito, normalmente el proceso se inicia con un servidor
WSGI de producción (ej. gunicorn) apuntando a `run:app`, en cuyo caso
este bloque __main__ no se ejecuta. Ver Procfile.
"""

import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(debug=debug, host="0.0.0.0", port=puerto)
