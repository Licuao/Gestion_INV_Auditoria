# Riesgos del Sistema
## Sistema de Gestión de Inventario y Movimientos en Bodega

## 1. Riesgos de Seguridad

| ID    | Riesgo | Impacto | Mitigación propuesta |
|-------|--------|---------|------------------------|
| RS-01 | `SECRET_KEY` con valor por defecto en el código fuente. | Alto | Forzar configuración vía variable de entorno obligatoria en producción; nunca usar el valor por defecto fuera de desarrollo. |
| RS-02 | No existe limitación de intentos de login (sin rate limiting), lo que permite ataques de fuerza bruta. | Medio-Alto | Implementar bloqueo temporal tras N intentos fallidos (p. ej. Flask-Limiter). |
| RS-03 | Las credenciales de prueba (admin/operador) quedan documentadas en el README y se cargan automáticamente. | Medio | En un entorno real, eliminar el seed de credenciales por defecto o forzar cambio de contraseña al primer login. |
| RS-04 | Cookies de sesión sin flags explícitos `Secure`/`HttpOnly` configurados a nivel de despliegue HTTPS. | Medio | Configurar `SESSION_COOKIE_SECURE=True` y `SESSION_COOKIE_HTTPONLY=True` al desplegar sobre HTTPS. |
| RS-05 | No hay control de roles granular (el rol "operador" tiene los mismos permisos que "admin" en las rutas actuales). | Medio | Implementar decoradores de autorización por rol (`@requiere_rol("admin")`) en operaciones sensibles como eliminar categorías. |
| RS-06 | Ausencia de protección CSRF explícita en formularios (Flask no la activa por defecto sin Flask-WTF). | Medio | Integrar Flask-WTF o `flask-seasurf` para tokens CSRF en todos los formularios POST. |

## 2. Riesgos Operacionales

| ID    | Riesgo | Impacto | Mitigación propuesta |
|-------|--------|---------|------------------------|
| RO-01 | Uso de SQLite como motor de base de datos en un entorno con múltiples usuarios concurrentes puede generar bloqueos de escritura. | Medio | Migrar a PostgreSQL/MySQL si el sistema escala a producción real con múltiples usuarios simultáneos. |
| RO-02 | No existe respaldo (backup) automatizado del archivo `inventario.db`. | Alto | Definir rutina de backup periódico (cron / tarea programada) y almacenamiento externo. |
| RO-03 | Errores de digitación en cantidades de movimientos pueden generar descuadres de stock si no se revisan observaciones. | Medio | Agregar confirmación visual de "stock resultante" antes de guardar el movimiento. |
| RO-04 | Dependencia de un único usuario administrador para gestionar categorías y resolver conflictos de eliminación. | Bajo-Medio | Definir política de al menos dos administradores activos. |

## 3. Riesgos de Mantenibilidad

| ID    | Riesgo | Impacto | Mitigación propuesta |
|-------|--------|---------|------------------------|
| RM-01 | Ausencia de pruebas automatizadas (unitarias/integración) en el repositorio entregado inicialmente. | Medio-Alto | Incorporar suite de pruebas con `pytest` cubriendo servicios y rutas críticas (ver Plan de Pruebas). |
| RM-02 | Validaciones de formularios duplicadas entre creación y edición de productos pueden desincronizarse si se modifican por separado. | Medio | Extraer las validaciones a una función/clase compartida (p. ej. usando Flask-WTF Forms). |
| RM-03 | El crecimiento del sistema (nuevos módulos como proveedores o bodegas múltiples) requiere extender el esquema relacional; sin migraciones formales (Alembic) esto es riesgoso. | Medio | Incorporar Flask-Migrate/Alembic para versionar cambios de esquema. |
| RM-04 | Documentación desactualizada si el código evoluciona sin mantener sincronizados los documentos de auditoría. | Bajo-Medio | Establecer proceso de revisión de documentación en cada Pull Request relevante. |

---

**Resumen:** los riesgos identificados son razonables y esperables para
un sistema de alcance académico. Ninguno es bloqueante para fines de
demostración, pero todos deberían abordarse antes de un despliegue en
un entorno productivo real con datos sensibles.
