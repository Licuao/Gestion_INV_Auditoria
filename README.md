# Sistema de Gestión de Inventario y Movimientos en Bodega

Proyecto académico (Ingeniería en Informática) — Sistema web de control de
inventario desarrollado con **Python 3, Flask, SQLAlchemy, SQLite y
Bootstrap 5**.

## 1. Estructura del proyecto

```
inventario/
├── app/
│   ├── __init__.py            # Application factory, registro de blueprints
│   ├── models/                # Modelos SQLAlchemy (Usuario, Categoria, Producto, Movimiento)
│   ├── routes/                # Blueprints (auth, dashboard, productos, categorias, movimientos)
│   ├── services/               # Lógica de negocio (seed inicial, inventario)
│   ├── templates/              # Vistas Jinja2 + Bootstrap 5
│   ├── static/                 # CSS y JS propios
│   └── database/               # Archivo inventario.db (SQLite, se genera solo)
├── database_schema.sql        # Script SQL documentado del esquema relacional
├── requirements.txt
├── run.py                      # Punto de entrada
└── docs/                       # Documentación de auditoría (ver más abajo)
```

## 2. Instalación y ejecución local

```bash
# 1. Crear entorno virtual (recomendado)
python3 -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar la aplicación
python run.py
```

La aplicación quedará disponible en **http://127.0.0.1:5000**

La base de datos SQLite (`app/database/inventario.db`) y los datos de
ejemplo (usuarios, categorías, productos y movimientos) se crean
automáticamente la primera vez que se ejecuta `run.py`.

## 3. Credenciales de prueba

| Rol       | Correo                 | Contraseña     |
|-----------|-------------------------|----------------|
| Admin     | admin@bodega.local      | Admin123*      |
| Operador  | operador@bodega.local   | Operador123*    |

> Las contraseñas se almacenan únicamente como hash (PBKDF2-SHA256 vía
> `werkzeug.security`), nunca en texto plano.

## 4. Funcionalidades incluidas

- Autenticación de usuarios con sesión (Flask-Login) y hash seguro de contraseñas.
- Dashboard con KPIs: total de productos, total de categorías, productos con stock bajo y últimos movimientos.
- CRUD completo de Productos (crear, editar, eliminar lógico, listar, buscar).
- CRUD completo de Categorías (con restricción de integridad referencial).
- Registro de Movimientos de inventario (entradas/salidas) con actualización automática y atómica del stock.
- Validaciones de negocio (códigos únicos, stock no negativo, stock insuficiente en salidas, etc.).

## 5. Documentación de auditoría

Toda la documentación solicitada para la auditoría de software se
encuentra en la carpeta `docs/`:

1. `01_requisitos.md` — Requisitos funcionales y no funcionales.
2. `02_casos_de_uso.md` — Casos de uso del sistema.
3. `03_arquitectura.md` — Arquitectura del sistema y diagrama Mermaid.
4. `04_riesgos.md` — Riesgos de seguridad, operacionales y de mantenimiento.
5. `05_auditoria_iso25010.md` — Auditoría simulada bajo norma ISO/IEC 25010.
6. `06_plan_de_pruebas.md` — Plan de pruebas (funcionales, validación, seguridad).
7. `07_manual_usuario.md` — Manual de usuario.

## 6. Notas técnicas

- El stock de un producto **nunca** se edita directamente desde el
  formulario de edición: solo se modifica a través del módulo de
  Movimientos, garantizando trazabilidad completa.
- La eliminación de productos es lógica (soft delete, campo `activo`)
  para no perder el historial de movimientos asociado.
- La eliminación de categorías está bloqueada si existen productos
  asociados, para preservar la integridad referencial.
