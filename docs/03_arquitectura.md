# Arquitectura del Sistema
## Sistema de Gestión de Inventario y Movimientos en Bodega

## 1. Visión general

El sistema sigue una arquitectura **monolítica en capas**, típica de
aplicaciones Flask de tamaño pequeño/mediano, organizada bajo el
patrón **Application Factory** + **Blueprints**, con separación clara
entre presentación, lógica de negocio y acceso a datos.

## 2. Frontend

- **Tecnología:** HTML5 + Jinja2 (motor de plantillas de Flask) + Bootstrap 5 + Bootstrap Icons.
- **Renderizado:** Server-Side Rendering (SSR). El servidor genera el HTML completo en cada petición; no hay una SPA ni framework JS pesado.
- **Componentes reutilizables:** `base.html` centraliza la navegación, el sistema de alertas (flash messages) y la carga de assets, evitando duplicación entre vistas.
- **Interactividad mínima en cliente:** JavaScript vainilla (`main.js`) solo para comportamientos de UI (auto-cierre de alertas) y componentes nativos de Bootstrap (modales de confirmación, navbar colapsable).

## 3. Backend

- **Framework:** Flask 3.x, usando el patrón *Application Factory* (`create_app()`), lo que permite instanciar la app de forma aislada para pruebas.
- **Organización modular (Blueprints):**
  - `auth_routes.py` — autenticación y sesión.
  - `dashboard_routes.py` — indicadores agregados.
  - `producto_routes.py` — CRUD de productos.
  - `categoria_routes.py` — CRUD de categorías.
  - `movimiento_routes.py` — registro y consulta de movimientos.
- **Capa de servicios:** la lógica de negocio sensible (actualización atómica de stock, validaciones de inventario, generación de datos iniciales) se aísla en `app/services/`, evitando que las rutas (controladores) contengan reglas de negocio complejas. Esto facilita pruebas unitarias y auditorías de lógica independientes de HTTP.
- **Autenticación:** Flask-Login gestiona el ciclo de vida de la sesión (cookies firmadas con `SECRET_KEY`); las contraseñas se verifican con `werkzeug.security` (hash PBKDF2-SHA256).

## 4. Base de Datos

- **Motor:** SQLite (archivo `app/database/inventario.db`), adecuado para un proyecto académico/demo por su simplicidad de despliegue (no requiere servidor de BD separado).
- **ORM:** SQLAlchemy (vía Flask-SQLAlchemy), que mapea las clases Python (`Usuario`, `Categoria`, `Producto`, `Movimiento`) a tablas relacionales, gestionando además las relaciones (`relationship`, `ForeignKey`) y restricciones de integridad.
- **Esquema:** ver `database_schema.sql` para el DDL completo y la explicación detallada de relaciones 1:N entre `categorias→productos`, `productos→movimientos` y `usuarios→movimientos`.

## 5. Diagrama de Arquitectura (Mermaid)

```mermaid
flowchart TB
    subgraph Cliente["Cliente (Navegador)"]
        UI["HTML5 + Bootstrap 5<br/>Plantillas Jinja2 renderizadas"]
    end

    subgraph Servidor["Servidor Flask"]
        direction TB
        Routes["Capa de Rutas (Blueprints)<br/>auth · dashboard · productos · categorias · movimientos"]
        Services["Capa de Servicios<br/>inventario_service · seed_service"]
        Models["Capa de Modelos (SQLAlchemy ORM)<br/>Usuario · Categoria · Producto · Movimiento"]
        Auth["Flask-Login<br/>Gestión de Sesión"]
    end

    subgraph Datos["Persistencia"]
        DB[("SQLite<br/>inventario.db")]
    end

    UI -- "HTTP Request (GET/POST)" --> Routes
    Routes -- "Valida sesión" --> Auth
    Routes -- "Invoca lógica de negocio" --> Services
    Services -- "Lee / Escribe" --> Models
    Routes -- "Consultas directas (lectura)" --> Models
    Models -- "SQL vía SQLAlchemy" --> DB
    Routes -- "HTML renderizado (Jinja2)" --> UI
```

## 6. Flujo típico de una operación (ejemplo: registrar salida de stock)

1. El navegador envía un `POST /movimientos/nuevo` con producto, tipo y cantidad.
2. La ruta `movimiento_routes.crear()` valida el formato de los datos recibidos.
3. La ruta delega la operación al servicio `inventario_service.registrar_movimiento()`.
4. El servicio valida reglas de negocio (stock suficiente) y, si son correctas, actualiza el modelo `Producto` y crea un registro `Movimiento` dentro de una misma transacción.
5. SQLAlchemy persiste ambos cambios de forma atómica en SQLite.
6. La ruta redirige al listado de movimientos, mostrando un mensaje flash de éxito o error.
