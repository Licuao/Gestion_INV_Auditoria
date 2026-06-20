-- =====================================================================
-- Sistema de Gestión de Inventario y Movimientos en Bodega
-- Script SQL - Esquema de Base de Datos (SQLite)
-- =====================================================================
-- Este script es generado automáticamente por SQLAlchemy al ejecutar
-- la aplicación (db.create_all()). Se entrega aquí también como
-- script DDL explícito para fines de documentación y auditoría.
-- =====================================================================

PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------------
-- Tabla: usuarios
-- Almacena las cuentas que pueden autenticarse en el sistema.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS usuarios (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre_completo      VARCHAR(120) NOT NULL,
    correo              VARCHAR(120) NOT NULL UNIQUE,
    password_hash       VARCHAR(255) NOT NULL,
    rol                 VARCHAR(20)  NOT NULL DEFAULT 'operador',
    activo              BOOLEAN      NOT NULL DEFAULT 1,
    fecha_creacion      DATETIME     DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS ix_usuarios_correo ON usuarios (correo);

-- ---------------------------------------------------------------------
-- Tabla: categorias
-- Clasificación de productos.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS categorias (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre          VARCHAR(80) NOT NULL UNIQUE,
    descripcion     VARCHAR(255),
    fecha_creacion  DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- ---------------------------------------------------------------------
-- Tabla: productos
-- Ítems gestionados en bodega. categoria_id referencia a categorias.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS productos (
    id                   INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo               VARCHAR(30)  NOT NULL UNIQUE,
    nombre               VARCHAR(120) NOT NULL,
    categoria_id         INTEGER      NOT NULL,
    stock                INTEGER      NOT NULL DEFAULT 0,
    stock_minimo         INTEGER      NOT NULL DEFAULT 5,
    precio               NUMERIC(12,2) NOT NULL DEFAULT 0,
    activo               BOOLEAN      NOT NULL DEFAULT 1,
    fecha_creacion       DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion  DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (categoria_id) REFERENCES categorias (id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS ix_productos_codigo ON productos (codigo);

-- ---------------------------------------------------------------------
-- Tabla: movimientos
-- Historial de entradas/salidas de stock. Es la fuente de verdad
-- auditable: el stock de "productos" debe poder reconstruirse a
-- partir de la suma de estos movimientos.
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS movimientos (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    producto_id     INTEGER     NOT NULL,
    usuario_id      INTEGER     NOT NULL,
    tipo            VARCHAR(10) NOT NULL CHECK (tipo IN ('ENTRADA', 'SALIDA')),
    cantidad        INTEGER     NOT NULL CHECK (cantidad > 0),
    observacion     VARCHAR(255),
    fecha           DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (producto_id) REFERENCES productos (id)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS ix_movimientos_fecha ON movimientos (fecha);

-- =====================================================================
-- EXPLICACIÓN DE RELACIONES (Modelo Entidad-Relación)
-- =====================================================================
--
-- 1) categorias (1) ----- (N) productos
--    Una categoría puede tener muchos productos; un producto
--    pertenece a exactamente una categoría (categoria_id es FK NOT NULL).
--    Regla de negocio aplicada en la capa de servicio: no se permite
--    eliminar una categoría mientras tenga productos asociados
--    (ON DELETE RESTRICT a nivel de BD + validación explícita en código).
--
-- 2) productos (1) ----- (N) movimientos
--    Un producto puede tener muchos movimientos de inventario (historial
--    de entradas/salidas). Si se elimina físicamente un producto, sus
--    movimientos se eliminan en cascada (ON DELETE CASCADE). En la
--    práctica la aplicación usa "soft delete" (campo activo=0) para
--    productos, preservando siempre el historial.
--
-- 3) usuarios (1) ----- (N) movimientos
--    Un usuario puede registrar muchos movimientos. Se restringe la
--    eliminación de usuarios que tengan movimientos asociados
--    (ON DELETE RESTRICT), preservando la trazabilidad de quién hizo
--    cada operación (requisito de auditoría).
--
-- Cardinalidades resumidas:
--   usuarios   1---N movimientos
--   productos  1---N movimientos
--   categorias 1---N productos
--
-- Todas las relaciones son 1:N (uno a muchos), normalizadas hasta
-- 3FN (Tercera Forma Normal): no hay dependencias transitivas ni
-- atributos multivaluados; cada tabla representa una única entidad.
-- =====================================================================
