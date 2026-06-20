# Plan de Pruebas
## Sistema de Gestión de Inventario y Movimientos en Bodega

Convenciones: **Resultado esperado** describe la condición de éxito.
Todas las pruebas asumen el entorno con los datos de ejemplo del seed
inicial (admin@bodega.local / Admin123*).

## A. Pruebas Funcionales

| ID    | Caso de Prueba | Pasos | Resultado Esperado |
|-------|-----------------|-------|----------------------|
| PF-01 | Login exitoso con credenciales válidas | Ingresar admin@bodega.local / Admin123* | Redirige al Dashboard, muestra nombre del usuario en navbar. |
| PF-02 | Acceso a ruta protegida sin sesión | Navegar directamente a `/dashboard` sin login | Redirige a `/login` con parámetro `next`. |
| PF-03 | Logout | Click en "Salir" estando autenticado | Sesión finalizada, redirige a login con mensaje informativo. |
| PF-04 | Dashboard refleja totales correctos | Comparar contador de productos del dashboard vs. listado real | Los números coinciden exactamente. |
| PF-05 | Crear producto válido | Completar formulario con código único y datos válidos | Producto creado, aparece en el listado, mensaje de éxito. |
| PF-06 | Editar producto existente | Cambiar nombre y precio de un producto | Cambios reflejados en el listado tras guardar. |
| PF-07 | Eliminar producto (soft delete) | Eliminar un producto desde el listado | El producto desaparece del listado pero sus movimientos previos siguen existiendo en la BD. |
| PF-08 | Buscar producto por código | Ingresar parte del código en el buscador | Solo se listan productos cuyo código contiene el término. |
| PF-09 | Buscar producto por nombre | Ingresar parte del nombre en el buscador | Solo se listan productos cuyo nombre contiene el término. |
| PF-10 | Crear categoría válida | Completar nombre y descripción | Categoría creada y visible en el listado. |
| PF-11 | Editar categoría existente | Cambiar nombre de una categoría sin productos asociados | Cambios reflejados correctamente. |
| PF-12 | Eliminar categoría sin productos | Eliminar una categoría vacía | Categoría eliminada físicamente de la BD. |
| PF-13 | Registrar movimiento de ENTRADA | Seleccionar producto, tipo Entrada, cantidad 10 | Stock del producto aumenta exactamente en 10. |
| PF-14 | Registrar movimiento de SALIDA con stock suficiente | Seleccionar producto con stock ≥ cantidad solicitada | Stock disminuye exactamente en la cantidad indicada. |
| PF-15 | Historial de movimientos ordenado | Revisar listado de `/movimientos/` | Los movimientos se muestran ordenados de más reciente a más antiguo. |

## B. Pruebas de Validación

| ID    | Caso de Prueba | Pasos | Resultado Esperado |
|-------|-----------------|-------|----------------------|
| PV-01 | Crear producto con código duplicado | Usar un código ya existente | El sistema rechaza la operación con mensaje de error específico. |
| PV-02 | Crear producto con campos vacíos | Enviar formulario sin nombre ni categoría | El sistema muestra errores indicando los campos obligatorios faltantes. |
| PV-03 | Crear producto con stock negativo | Ingresar -5 en el campo stock | El sistema rechaza la operación ("no pueden ser negativos"). |
| PV-04 | Crear producto con precio no numérico | Ingresar texto en el campo precio | El sistema rechaza la operación indicando formato inválido. |
| PV-05 | Registrar salida mayor al stock disponible | Solicitar salida de 9999 unidades de un producto con stock 20 | El sistema rechaza la operación mostrando "Stock insuficiente" y el stock no cambia. |
| PV-06 | Registrar movimiento con cantidad cero | Ingresar cantidad = 0 | El sistema rechaza la operación ("la cantidad debe ser mayor a cero"). |
| PV-07 | Crear categoría con nombre duplicado | Usar un nombre de categoría ya existente | El sistema rechaza la operación informando la duplicidad. |
| PV-08 | Eliminar categoría con productos asociados | Intentar eliminar una categoría que tiene productos | El sistema bloquea la eliminación e informa cuántos productos la referencian. |
| PV-09 | Editar producto con código que pertenece a otro | Cambiar el código de un producto al de otro producto existente | El sistema rechaza el cambio por duplicidad de código. |

## C. Pruebas de Seguridad

| ID    | Caso de Prueba | Pasos | Resultado Esperado |
|-------|-----------------|-------|----------------------|
| PS-01 | Verificar hash de contraseñas en BD | Inspeccionar columna `password_hash` en la tabla `usuarios` | El valor almacenado es un hash (no se ve la contraseña en texto plano). |
| PS-02 | Login con contraseña incorrecta | Ingresar correo válido con contraseña incorrecta | El sistema rechaza el acceso sin indicar si el correo existe o no (mensaje genérico). |
| PS-03 | Acceso directo a rutas protegidas sin autenticación | Navegar a `/productos/`, `/categorias/`, `/movimientos/` sin sesión | Todas las rutas redirigen a `/login`. |
| PS-04 | Inyección SQL básica en formularios | Ingresar `' OR '1'='1` en campo de búsqueda de productos | El ORM (SQLAlchemy) parametriza la consulta; no se produce ejecución de SQL arbitrario ni se exponen datos no autorizados. |
| PS-05 | Persistencia de sesión tras reinicio de servidor | Reiniciar el servidor Flask y refrescar el navegador | La sesión expira (cookie firmada con SECRET_KEY de la nueva instancia), forzando nuevo login si la clave cambió. |
| PS-06 | Acceso a usuario inactivo | Marcar un usuario como `activo=False` directamente en BD e intentar login | El sistema rechaza el login aunque la contraseña sea correcta. |

---

**Total de casos de prueba documentados: 30** (15 funcionales + 9 de
validación + 6 de seguridad), superando el mínimo de 20 solicitado.
