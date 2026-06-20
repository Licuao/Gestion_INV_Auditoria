# Casos de Uso
## Sistema de Gestión de Inventario y Movimientos en Bodega

---

### CU-01: Iniciar Sesión
- **Actor:** Usuario (Admin u Operador)
- **Flujo principal:**
  1. El usuario accede a la pantalla de login.
  2. Ingresa su correo electrónico y contraseña.
  3. El sistema valida las credenciales contra la base de datos.
  4. El sistema crea la sesión y redirige al Dashboard.
- **Flujo alternativo:**
  - 3a. Si las credenciales son incorrectas, el sistema muestra el mensaje "Correo o contraseña incorrectos" y permanece en la pantalla de login.
  - 3b. Si el usuario está inactivo (`activo = false`), el sistema rechaza el acceso aunque la contraseña sea correcta.

---

### CU-02: Cerrar Sesión
- **Actor:** Usuario autenticado
- **Flujo principal:**
  1. El usuario hace clic en "Salir" desde el menú de navegación.
  2. El sistema invalida la sesión activa.
  3. El sistema redirige a la pantalla de login con un mensaje de confirmación.
- **Flujo alternativo:**
  - No aplica (operación determinística sin condiciones de error relevantes).

---

### CU-03: Visualizar Dashboard
- **Actor:** Usuario autenticado
- **Flujo principal:**
  1. El usuario ingresa al sistema o navega a "Dashboard".
  2. El sistema calcula el total de productos activos, total de categorías y productos con stock bajo.
  3. El sistema obtiene los últimos 8 movimientos registrados.
  4. El sistema renderiza los indicadores en tarjetas y tablas.
- **Flujo alternativo:**
  - 3a. Si no existen movimientos registrados, se muestra el mensaje "Aún no hay movimientos registrados".
  - 2a. Si no hay productos con stock bajo, se muestra un mensaje de estado positivo en vez de la tabla.

---

### CU-04: Registrar Nuevo Producto
- **Actor:** Usuario autenticado (típicamente Admin)
- **Flujo principal:**
  1. El usuario accede a "Productos" → "Nuevo Producto".
  2. Completa código, nombre, categoría, stock inicial, stock mínimo y precio.
  3. El sistema valida unicidad del código y completitud de los campos.
  4. El sistema crea el producto y redirige al listado con mensaje de éxito.
- **Flujo alternativo:**
  - 3a. Si el código ya existe, el sistema muestra el error y mantiene los datos ingresados en el formulario.
  - 3b. Si el stock, stock mínimo o precio no son numéricos o son negativos, el sistema rechaza la operación indicando el campo específico.

---

### CU-05: Editar Producto
- **Actor:** Usuario autenticado
- **Flujo principal:**
  1. El usuario selecciona un producto desde el listado y pulsa "Editar".
  2. Modifica nombre, categoría, stock mínimo y/o precio (el stock no es editable directamente).
  3. El sistema valida los datos y guarda los cambios.
  4. El sistema redirige al listado con mensaje de confirmación.
- **Flujo alternativo:**
  - 3a. Si el nuevo código ingresado pertenece a otro producto distinto, el sistema rechaza el cambio.

---

### CU-06: Eliminar Producto
- **Actor:** Usuario autenticado
- **Flujo principal:**
  1. El usuario pulsa "Eliminar" sobre un producto en el listado.
  2. El sistema solicita confirmación mediante un modal.
  3. El usuario confirma la eliminación.
  4. El sistema marca el producto como inactivo (soft delete) y lo oculta del listado, preservando su historial de movimientos.
- **Flujo alternativo:**
  - 3a. Si el usuario cancela en el modal, no se realiza ninguna acción.

---

### CU-07: Buscar Productos
- **Actor:** Usuario autenticado
- **Flujo principal:**
  1. El usuario ingresa un término de búsqueda en el campo correspondiente del listado de productos.
  2. El sistema filtra productos cuyo código o nombre coincida parcialmente (case-insensitive) con el término.
  3. El sistema muestra los resultados filtrados.
- **Flujo alternativo:**
  - 2a. Si no hay coincidencias, el sistema muestra "No se encontraron productos".
  - 3a. El usuario puede limpiar el filtro con el botón de limpiar búsqueda, volviendo al listado completo.

---

### CU-08: Gestionar Categorías (CRUD)
- **Actor:** Usuario autenticado
- **Flujo principal:**
  1. El usuario accede a "Categorías".
  2. Puede crear una nueva categoría (nombre y descripción), editar una existente o eliminarla.
  3. El sistema valida unicidad del nombre de categoría.
  4. El sistema persiste el cambio y actualiza el listado.
- **Flujo alternativo:**
  - 3a. Al intentar eliminar una categoría con productos asociados, el sistema rechaza la operación e informa la cantidad de productos que la referencian.
  - 3b. Al crear/editar con un nombre duplicado, el sistema rechaza la operación.

---

### CU-09: Registrar Movimiento de Entrada
- **Actor:** Usuario autenticado
- **Flujo principal:**
  1. El usuario accede a "Movimientos" → "Nuevo Movimiento".
  2. Selecciona un producto, tipo "Entrada", cantidad y observación opcional.
  3. El sistema valida que la cantidad sea un entero positivo.
  4. El sistema incrementa el stock del producto y registra el movimiento con fecha y usuario responsable.
- **Flujo alternativo:**
  - 3a. Si la cantidad es cero, negativa o no numérica, el sistema rechaza la operación.

---

### CU-10: Registrar Movimiento de Salida
- **Actor:** Usuario autenticado
- **Flujo principal:**
  1. El usuario accede a "Movimientos" → "Nuevo Movimiento".
  2. Selecciona un producto, tipo "Salida", cantidad y observación opcional.
  3. El sistema valida que el stock disponible sea suficiente para la salida solicitada.
  4. El sistema descuenta el stock del producto y registra el movimiento.
- **Flujo alternativo:**
  - 3a. Si la cantidad solicitada supera el stock disponible, el sistema rechaza la operación mostrando el stock disponible y el solicitado, sin modificar el inventario.

---

*(Total: 10 casos de uso, supera el mínimo de 8 solicitado.)*
