"""
Servicio: Seed de datos iniciales.
Crea un usuario administrador por defecto y categorías/productos
de ejemplo SOLO si la base de datos está vacía, para que el sistema
sea ejecutable inmediatamente tras la primera instalación.
"""

from datetime import datetime, timedelta


def poblar_datos_iniciales(db):
    from app.models.usuario import Usuario
    from app.models.categoria import Categoria
    from app.models.producto import Producto
    from app.models.movimiento import Movimiento

    if Usuario.query.first():
        return  # Ya existen datos, no se vuelve a poblar

    # --- Usuario administrador ---
    admin = Usuario(
        nombre_completo="Administrador del Sistema",
        correo="admin@bodega.local",
        rol="admin",
    )
    admin.set_password("Admin123*")
    db.session.add(admin)

    operador = Usuario(
        nombre_completo="Operador de Bodega",
        correo="operador@bodega.local",
        rol="operador",
    )
    operador.set_password("Operador123*")
    db.session.add(operador)
    db.session.commit()

    # --- Categorías de ejemplo ---
    cat_electronica = Categoria(nombre="Electrónica", descripcion="Componentes y dispositivos electrónicos")
    cat_oficina = Categoria(nombre="Oficina", descripcion="Insumos de oficina y papelería")
    cat_limpieza = Categoria(nombre="Limpieza", descripcion="Artículos de aseo e higiene")
    db.session.add_all([cat_electronica, cat_oficina, cat_limpieza])
    db.session.commit()

    # --- Productos de ejemplo ---
    productos = [
        Producto(codigo="ELEC-001", nombre="Mouse óptico USB", categoria_id=cat_electronica.id,
                  stock=25, stock_minimo=10, precio=4990),
        Producto(codigo="ELEC-002", nombre="Teclado mecánico", categoria_id=cat_electronica.id,
                  stock=8, stock_minimo=10, precio=19990),
        Producto(codigo="OFI-001", nombre="Resma papel carta", categoria_id=cat_oficina.id,
                  stock=40, stock_minimo=15, precio=3490),
        Producto(codigo="OFI-002", nombre="Caja de lápices grafito", categoria_id=cat_oficina.id,
                  stock=3, stock_minimo=5, precio=1490),
        Producto(codigo="LIMP-001", nombre="Alcohol gel 1L", categoria_id=cat_limpieza.id,
                  stock=12, stock_minimo=8, precio=2990),
    ]
    db.session.add_all(productos)
    db.session.commit()

    # --- Movimientos de ejemplo (históricos) ---
    hace_3_dias = datetime.utcnow() - timedelta(days=3)
    hace_1_dia = datetime.utcnow() - timedelta(days=1)

    movimientos = [
        Movimiento(producto_id=productos[0].id, usuario_id=admin.id, tipo="ENTRADA",
                   cantidad=25, observacion="Stock inicial", fecha=hace_3_dias),
        Movimiento(producto_id=productos[1].id, usuario_id=admin.id, tipo="ENTRADA",
                   cantidad=15, observacion="Stock inicial", fecha=hace_3_dias),
        Movimiento(producto_id=productos[1].id, usuario_id=operador.id, tipo="SALIDA",
                   cantidad=7, observacion="Despacho a sucursal", fecha=hace_1_dia),
        Movimiento(producto_id=productos[3].id, usuario_id=operador.id, tipo="SALIDA",
                   cantidad=2, observacion="Uso interno administración", fecha=hace_1_dia),
    ]
    db.session.add_all(movimientos)
    db.session.commit()
