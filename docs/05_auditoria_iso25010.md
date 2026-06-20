# Auditoría de Software — Norma ISO/IEC 25010
## Sistema de Gestión de Inventario y Movimientos en Bodega

Esta auditoría simulada evalúa el sistema bajo las ocho características
de calidad definidas por el modelo **ISO/IEC 25010**. Cada característica
se evalúa con fortalezas, debilidades y recomendaciones concretas.

---

## 1. Funcionalidad (Functional Suitability)

**Fortalezas**
- Cubre el ciclo completo de gestión de inventario: productos, categorías y movimientos, con actualización automática de stock.
- Incluye validaciones de negocio relevantes (código único, stock suficiente, integridad referencial de categorías).

**Debilidades**
- No existe gestión de roles diferenciada en la capa de autorización (todo usuario autenticado puede ejecutar todas las operaciones).
- No hay reportes exportables (PDF/Excel) de inventario o movimientos.

**Recomendaciones**
- Incorporar control de acceso basado en roles (RBAC) a nivel de rutas.
- Agregar exportación de reportes para auditorías externas.

---

## 2. Confiabilidad (Reliability)

**Fortalezas**
- Las operaciones de actualización de stock se realizan dentro de una misma transacción (commit conjunto de `Movimiento` y `Producto`), evitando estados inconsistentes.
- Manejo explícito de excepciones de negocio (`StockInsuficienteError`).

**Debilidades**
- No hay manejo global de errores HTTP 500 con páginas amigables; un error no controlado expondría trazas técnicas (en modo debug).
- No existen pruebas de carga ni mecanismos de recuperación ante fallos del proceso.

**Recomendaciones**
- Definir manejadores de error personalizados (`@app.errorhandler`) para 404/500.
- Desactivar `debug=True` en cualquier entorno que no sea desarrollo local.

---

## 3. Usabilidad (Usability)

**Fortalezas**
- Interfaz consistente basada en Bootstrap 5, con iconografía clara (Bootstrap Icons) y mensajes de retroalimentación (flash messages).
- Formularios con validaciones y mensajes de error específicos por campo.

**Debilidades**
- No hay validaciones en tiempo real en el cliente (JavaScript); todas las validaciones ocurren tras el envío del formulario.
- No se incluyen atajos de teclado ni mensajes de ayuda contextual (tooltips) extensos.

**Recomendaciones**
- Agregar validación HTML5/JS en cliente como primera barrera (sin reemplazar la validación de servidor).
- Incluir tooltips explicativos en campos como "stock mínimo".

---

## 4. Eficiencia de Desempeño (Performance Efficiency)

**Fortalezas**
- Consultas simples y directas mediante ORM, adecuadas para volúmenes de datos académicos.
- Uso de índices en columnas de búsqueda frecuente (`codigo`, `correo`, `fecha`).

**Debilidades**
- El cálculo de "productos con stock bajo" se realiza iterando en Python sobre todos los productos activos en memoria, en vez de filtrar directamente en SQL.
- SQLite no es óptimo para alta concurrencia de escritura.

**Recomendaciones**
- Reescribir el filtro de stock bajo como una consulta SQL (`WHERE stock <= stock_minimo`) para escalar mejor con grandes volúmenes.
- Evaluar migración a un motor de BD relacional con mejor soporte de concurrencia si el sistema crece.

---

## 5. Mantenibilidad (Maintainability)

**Fortalezas**
- Arquitectura en capas clara (modelos, rutas, servicios, plantillas), con responsabilidades bien separadas.
- Código ampliamente comentado con docstrings explicativos por módulo.

**Debilidades**
- Ausencia de pruebas automatizadas formales (carpeta `tests/`) entregadas junto al código fuente inicial.
- No se usan migraciones de esquema (Alembic), lo que dificulta evolucionar la BD de forma controlada.

**Recomendaciones**
- Incorporar `pytest` con cobertura sobre servicios críticos (ver Plan de Pruebas adjunto).
- Adoptar Flask-Migrate para gestionar cambios futuros del esquema.

---

## 6. Seguridad (Security)

**Fortalezas**
- Contraseñas almacenadas con hash seguro (PBKDF2-SHA256), nunca en texto plano.
- Todas las rutas funcionales (excepto login) están protegidas con `@login_required`.

**Debilidades**
- Sin protección CSRF explícita en los formularios POST.
- Sin control de roles granular ni límite de intentos de login.
- `SECRET_KEY` por defecto en el código fuente (riesgo si se despliega sin sobrescribirla).

**Recomendaciones**
- Integrar Flask-WTF para tokens CSRF automáticos.
- Implementar autorización por rol y bloqueo tras intentos fallidos repetidos.
- Forzar `SECRET_KEY` vía variable de entorno obligatoria, sin valor por defecto en producción.

---

## 7. Compatibilidad (Compatibility)

**Fortalezas**
- Bootstrap 5 garantiza renderizado consistente entre navegadores modernos (Chrome, Firefox, Edge, Safari).
- SQLite es portable y no introduce dependencias de infraestructura externas.

**Debilidades**
- No se ha probado explícitamente la integración con sistemas externos (ERP, e-commerce) ni existe una API REST documentada para terceros.

**Recomendaciones**
- Si se requiere interoperabilidad, expandir el sistema con una API REST (Flask + Marshmallow/Flask-RESTX) documentada con OpenAPI/Swagger.

---

## 8. Portabilidad (Portability)

**Fortalezas**
- Stack 100% basado en Python multiplataforma (Windows, Linux, macOS).
- Dependencias mínimas y acotadas en `requirements.txt`, sin binarios nativos complejos.

**Debilidades**
- No se entrega un `Dockerfile` ni script de despliegue automatizado.
- La ruta de la base de datos SQLite está construida sobre rutas absolutas del sistema de archivos local, lo que requiere ajuste manual en algunos entornos.

**Recomendaciones**
- Agregar un `Dockerfile` y `docker-compose.yml` para estandarizar el despliegue.
- Parametrizar completamente la ruta de la base de datos vía variable de entorno.

---

## Conclusión General de la Auditoría

El sistema cumple de forma satisfactoria con los requisitos funcionales
definidos para un proyecto académico de gestión de inventario,
demostrando buenas prácticas de separación de capas, manejo
transaccional del stock y almacenamiento seguro de credenciales. Las
debilidades identificadas son típicas de un MVP (Producto Mínimo
Viable) y se concentran principalmente en seguridad avanzada (CSRF,
roles, rate limiting), pruebas automatizadas y portabilidad de
despliegue — todas abordables en iteraciones futuras sin requerir
cambios estructurales mayores.
