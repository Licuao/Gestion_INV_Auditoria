# Manual de Usuario
## Sistema de Gestión de Inventario y Movimientos en Bodega

## 1. Instalación

### Requisitos previos
- Python 3.10 o superior instalado.
- Acceso a una terminal/línea de comandos.

### Pasos de instalación

1. Descomprimir el proyecto en una carpeta de su elección.
2. Abrir una terminal dentro de la carpeta del proyecto (`inventario/`).
3. (Recomendado) Crear un entorno virtual:
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # En Windows: venv\Scripts\activate
   ```
4. Instalar las dependencias del proyecto:
   ```bash
   pip install -r requirements.txt
   ```
5. Ejecutar la aplicación:
   ```bash
   python run.py
   ```
6. Abrir un navegador web y acceder a: **http://127.0.0.1:5000**

> La primera vez que se ejecuta, el sistema crea automáticamente la
> base de datos (`app/database/inventario.db`) junto con usuarios,
> categorías, productos y movimientos de ejemplo.

## 2. Inicio de Sesión

1. Al acceder a la aplicación, se mostrará la pantalla de **Iniciar Sesión**.
2. Ingrese su correo electrónico y contraseña.
3. Credenciales de prueba disponibles:
   - **Administrador:** `admin@bodega.local` / `Admin123*`
   - **Operador:** `operador@bodega.local` / `Operador123*`
4. Presione **Ingresar**. Si las credenciales son correctas, será redirigido al **Dashboard**.
5. Para cerrar sesión, haga clic en **Salir** en la esquina superior derecha del menú.

## 3. Dashboard

Al ingresar, el Dashboard muestra:
- **Total de Productos:** cantidad de productos activos en el sistema.
- **Total de Categorías:** cantidad de categorías registradas.
- **Productos con Stock Bajo:** productos cuyo stock actual es igual o menor a su stock mínimo definido, resaltados en una tabla de alerta.
- **Últimos Movimientos:** los 8 movimientos de inventario más recientes, con fecha, producto, tipo (Entrada/Salida) y cantidad.

## 4. Gestión de Productos

### 4.1 Ver listado de productos
- Acceda al menú **Productos**. Se mostrará una tabla con código, nombre, categoría, stock, stock mínimo y precio de cada producto.
- Los productos con stock bajo se destacan con una etiqueta roja en la columna "Stock".

### 4.2 Buscar productos
- Utilice el campo de búsqueda sobre el listado e ingrese parte del código o nombre del producto.
- Presione el botón de búsqueda (ícono de lupa) o Enter.
- Para limpiar el filtro, haga clic en el botón con ícono de "X".

### 4.3 Crear un producto
1. Haga clic en **Nuevo Producto**.
2. Complete: código (único), nombre, categoría, stock inicial, stock mínimo y precio.
3. Haga clic en **Guardar**.

### 4.4 Editar un producto
1. En el listado, haga clic en el ícono de lápiz junto al producto deseado.
2. Modifique los campos necesarios (nombre, categoría, stock mínimo, precio).
   > Nota: el campo **Stock** aparece de solo lectura; para modificarlo debe registrar un **Movimiento** (ver sección 6).
3. Haga clic en **Guardar**.

### 4.5 Eliminar un producto
1. En el listado, haga clic en el ícono de papelera junto al producto.
2. Confirme la eliminación en la ventana emergente.
3. El producto deja de aparecer en el listado, pero su historial de movimientos se conserva internamente.

## 5. Gestión de Categorías

### 5.1 Ver listado de categorías
- Acceda al menú **Categorías** para ver nombre, descripción y cantidad de productos asociados a cada una.

### 5.2 Crear una categoría
1. Haga clic en **Nueva Categoría**.
2. Ingrese nombre (obligatorio y único) y descripción (opcional).
3. Haga clic en **Guardar**.

### 5.3 Editar una categoría
1. Haga clic en el ícono de lápiz junto a la categoría.
2. Modifique nombre y/o descripción.
3. Haga clic en **Guardar**.

### 5.4 Eliminar una categoría
1. Haga clic en el ícono de papelera junto a la categoría.
2. Si la categoría **no tiene productos asociados**, confirme la eliminación.
3. Si la categoría **tiene productos asociados**, el sistema bloqueará la eliminación y deberá reasignar o eliminar primero esos productos.

## 6. Gestión de Movimientos de Inventario

### 6.1 Ver historial de movimientos
- Acceda al menú **Movimientos** para ver el historial completo: fecha, producto, tipo (Entrada/Salida), cantidad, observación y usuario responsable.

### 6.2 Registrar una Entrada de stock
1. Haga clic en **Nuevo Movimiento**.
2. Seleccione el producto.
3. Marque el tipo **Entrada**.
4. Ingrese la cantidad a sumar al stock.
5. (Opcional) Agregue una observación, por ejemplo: "Recepción de proveedor".
6. Haga clic en **Registrar Movimiento**. El stock del producto se incrementará automáticamente.

### 6.3 Registrar una Salida de stock
1. Haga clic en **Nuevo Movimiento**.
2. Seleccione el producto.
3. Marque el tipo **Salida**.
4. Ingrese la cantidad a descontar del stock.
5. (Opcional) Agregue una observación, por ejemplo: "Despacho a sucursal".
6. Haga clic en **Registrar Movimiento**.
   > Si la cantidad solicitada supera el stock disponible, el sistema mostrará un mensaje de error y no se realizará ningún cambio.

## 7. Preguntas frecuentes

**¿Por qué no puedo editar el stock directamente en el formulario de producto?**
Para mantener un historial auditable y confiable, el stock solo puede
modificarse a través del módulo de Movimientos, garantizando que cada
cambio quede registrado con fecha, tipo, cantidad y usuario responsable.

**¿Qué pasa si elimino un producto por error?**
La eliminación es lógica (no se borra físicamente); contacte al
administrador del sistema para reactivarlo directamente en la base de
datos si es necesario, ya que la interfaz actual no incluye una opción
de "restaurar" producto.
