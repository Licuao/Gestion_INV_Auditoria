# Documento de Requisitos
## Sistema de Gestión de Inventario y Movimientos en Bodega

## 1. Requisitos Funcionales (RF)

| ID    | Requisito |
|-------|-----------|
| RF-01 | El sistema debe permitir a un usuario autenticarse mediante correo y contraseña. |
| RF-02 | El sistema debe permitir cerrar sesión (logout) de forma explícita. |
| RF-03 | El sistema debe almacenar las contraseñas de los usuarios utilizando hash seguro (nunca en texto plano). |
| RF-04 | El sistema debe mantener la sesión activa del usuario autenticado mientras navega entre módulos. |
| RF-05 | El sistema debe mostrar un dashboard con el total de productos activos registrados. |
| RF-06 | El sistema debe mostrar en el dashboard el total de categorías registradas. |
| RF-07 | El sistema debe mostrar en el dashboard los productos cuyo stock esté en o bajo su stock mínimo. |
| RF-08 | El sistema debe mostrar en el dashboard los últimos movimientos de inventario registrados. |
| RF-09 | El sistema debe permitir crear un nuevo producto indicando código, nombre, categoría, stock mínimo y precio. |
| RF-10 | El sistema debe permitir editar los datos de un producto existente (excepto el stock, que se gestiona vía movimientos). |
| RF-11 | El sistema debe permitir eliminar (lógicamente) un producto, preservando su historial de movimientos. |
| RF-12 | El sistema debe permitir listar todos los productos activos. |
| RF-13 | El sistema debe permitir buscar productos por código o nombre. |
| RF-14 | El sistema debe validar que el código de un producto sea único en el sistema. |
| RF-15 | El sistema debe permitir crear, editar, listar y eliminar categorías de productos. |
| RF-16 | El sistema debe impedir la eliminación de una categoría que tenga productos asociados. |
| RF-17 | El sistema debe permitir registrar un movimiento de inventario de tipo ENTRADA, indicando producto, cantidad y observación. |
| RF-18 | El sistema debe permitir registrar un movimiento de inventario de tipo SALIDA, validando que exista stock suficiente. |
| RF-19 | El sistema debe actualizar automáticamente el stock del producto al registrar cualquier movimiento. |
| RF-20 | El sistema debe registrar la fecha/hora y el usuario responsable de cada movimiento, para fines de trazabilidad. |
| RF-21 | El sistema debe permitir consultar el historial completo de movimientos de inventario. |

*(Total: 21 requisitos funcionales, supera el mínimo de 15 solicitado.)*

## 2. Requisitos No Funcionales (RNF)

| ID     | Categoría        | Requisito |
|--------|------------------|-----------|
| RNF-01 | Seguridad        | Las contraseñas deben almacenarse cifradas mediante un algoritmo de hashing robusto (PBKDF2-SHA256 o equivalente). |
| RNF-02 | Seguridad        | Todas las rutas del sistema (excepto login) deben requerir sesión autenticada activa. |
| RNF-03 | Usabilidad       | La interfaz debe ser responsiva y utilizable tanto en escritorio como en dispositivos móviles (Bootstrap 5). |
| RNF-04 | Usabilidad       | El sistema debe entregar retroalimentación visual (mensajes de éxito/error) ante cada acción del usuario. |
| RNF-05 | Rendimiento      | Las consultas de listado de productos y movimientos deben responder en menos de 1 segundo bajo carga normal (dataset académico). |
| RNF-06 | Mantenibilidad   | El código debe organizarse en capas (modelos, rutas, servicios, plantillas) siguiendo el patrón MVC/Application Factory. |
| RNF-07 | Mantenibilidad   | El código debe estar documentado mediante docstrings y comentarios explicativos en cada módulo. |
| RNF-08 | Portabilidad     | El sistema debe poder ejecutarse en cualquier sistema operativo (Windows, Linux, macOS) que soporte Python 3.10+. |
| RNF-09 | Compatibilidad   | La interfaz debe visualizarse correctamente en los navegadores modernos (Chrome, Firefox, Edge). |
| RNF-10 | Confiabilidad    | La actualización de stock debe ser atómica: ante un error, ni el movimiento ni el cambio de stock deben persistirse parcialmente. |
| RNF-11 | Disponibilidad   | El sistema debe iniciar sin errores y poblar datos mínimos de prueba automáticamente en su primera ejecución. |
| RNF-12 | Escalabilidad    | El modelo de datos debe permitir agregar nuevas entidades (p. ej. proveedores, bodegas) sin romper el esquema actual. |

*(Total: 12 requisitos no funcionales, supera el mínimo de 10 solicitado.)*
