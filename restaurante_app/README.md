# Restaurante App - Semana 11

## Información del estudiante

- Nombre: Alex German Toaquiza Valiente
- Paralelo: "F"

---

# Descripción del sistema

Restaurante App es una aplicación desarrollada en Python utilizando Programación Orientada a Objetos. El sistema permite administrar productos, usuarios y ventas de un restaurante.

La aplicación registra productos disponibles, usuarios registrados y las ventas realizadas. Toda la información se almacena en archivos JSON para garantizar la persistencia de los datos entre ejecuciones.

---

# Estructura del proyecto

```text
restaurante_app
│
├── datos
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
│
├── modelos
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
│
├── servicios
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
│
├── main.py
└── README.md
```

---

# Responsabilidad de los componentes

## producto.py

Representa los productos del restaurante.

Contiene:

- Código.
- Nombre.
- Categoría.
- Precio.
- Stock disponible.

También permite disminuir el stock cuando se realiza una venta.

## usuario.py

Representa a los usuarios registrados en el sistema.

Contiene:

- Identificación.
- Nombre.
- Correo electrónico.

## venta.py

Representa la relación entre un usuario y un producto vendido.

Contiene:

- Identificación del usuario.
- Código del producto.
- Cantidad vendida.

## restaurante.py

Contiene la lógica principal del sistema.

Se encarga de:

- Administrar productos.
- Administrar usuarios.
- Registrar ventas.
- Validar stock.
- Buscar información.
- Consultar ventas por usuario.

## archivo_servicio.py

Gestiona la persistencia de datos.

Se encarga de:

- Guardar productos en productos.json.
- Guardar usuarios en usuarios.json.
- Guardar ventas en ventas.json.
- Recuperar la información al iniciar el programa.

## main.py

Es el punto de entrada de la aplicación.

Se encarga de:

- Mostrar el menú.
- Solicitar datos al usuario.
- Ejecutar las operaciones disponibles.

---

# Funcionamiento del stock

Cada producto posee un atributo llamado stock que representa la cantidad disponible.

Antes de realizar una venta el sistema verifica:

- Que el producto exista.
- Que la cantidad solicitada sea mayor a cero.
- Que exista stock suficiente.

Cuando la venta es válida:

1. Se registra la venta.
2. Se descuenta la cantidad vendida del stock.
3. Se actualiza el archivo productos.json.

Ejemplo:

Antes de vender:

```text
Hamburguesa
Stock: 10
Cantidad vendida: 2
```

Después de vender:

```text
Hamburguesa
Stock: 8
```

---

# Relación Usuario – Producto mediante Venta

La entidad Venta permite relacionar un usuario con un producto.

Flujo de la operación:

```text
Usuario registrado
        ↓
Producto existente
        ↓
Validar cantidad
        ↓
Validar stock
        ↓
Crear objeto Venta
        ↓
Registrar venta
        ↓
Actualizar stock
        ↓
Guardar información
```

Cada venta almacena:

- Usuario que realiza la compra.
- Producto vendido.
- Cantidad adquirida.

---

# Persistencia de datos

La información se almacena mediante archivos JSON.

## productos.json

Almacena:

- Código
- Nombre
- Categoría
- Precio
- Stock

## usuarios.json

Almacena:

- Identificación
- Nombre
- Correo

## ventas.json

Almacena:

- Identificación del usuario
- Código del producto
- Cantidad vendida

Al iniciar el programa la información es cargada nuevamente y convertida a objetos del sistema.

---

# Excepciones controladas

La aplicación controla las siguientes excepciones:

## FileNotFoundError

Se utiliza cuando un archivo JSON no existe.

## JSONDecodeError

Se utiliza cuando un archivo JSON contiene información inválida.

## PermissionError

Se utiliza cuando existe un problema de permisos de lectura o escritura.

## ValueError

Se utiliza para validar datos ingresados por el usuario.

---

# Funcionalidades implementadas

- Registrar productos.
- Registrar usuarios.
- Realizar ventas.
- Consultar ventas por usuario.
- Listar productos.
- Listar usuarios.
- Persistencia de productos.
- Persistencia de usuarios.
- Persistencia de ventas.
- Control de stock.

---

# Forma de ejecución

Ubicarse en la carpeta del proyecto y ejecutar:

```bash
python restaurante_app/main.py
```

---

# Pruebas realizadas

Se realizaron las siguientes pruebas:

1. Registro de usuarios.
2. Registro de productos.
3. Registro de ventas.
4. Verificación de disminución del stock.
5. Consulta de ventas por usuario.
6. Verificación de persistencia en archivos JSON.
7. Reinicio de la aplicación para comprobar recuperación de datos.
8. Validación de ventas con cantidad superior al stock disponible.
9. Validación de productos y usuarios inexistentes.

Todas las pruebas se ejecutaron correctamente.

---

# Conclusión

Durante la Semana 11 se amplió el proyecto Restaurante App incorporando la entidad Venta para relacionar usuarios y productos. Además, se implementó el control de stock y la persistencia completa de productos, usuarios y ventas mediante archivos JSON. El sistema mantiene una estructura organizada basada en Programación Orientada a Objetos y cumple con los requisitos establecidos para la actividad.