# Restaurante App - Semana 12

## Descripción

Restaurante App es una aplicación desarrollada en Python que permite gestionar productos, usuarios y ventas de un restaurante. El sistema mantiene el control de stock, registra ventas realizadas por los usuarios y almacena la información de forma persistente mediante archivos JSON.

En esta versión correspondiente a la Semana 12 se implementaron mejoras en el uso de colecciones para optimizar las búsquedas y consultas más frecuentes, manteniendo la arquitectura modular desarrollada durante las semanas anteriores.

---

## Estructura del Proyecto

```
restaurante_app/
├── datos/
│   ├── productos.json
│   ├── usuarios.json
│   └── ventas.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── usuario.py
│   └── venta.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── main.py
└── README.md
```

---

## Funcionalidades

- Registro de productos.
- Registro de usuarios.
- Búsqueda de productos por código.
- Búsqueda de usuarios por identificación.
- Registro de ventas.
- Consulta de ventas realizadas por un usuario.
- Control automático de stock.
- Persistencia de datos mediante archivos JSON.
- Recuperación automática de información al reiniciar el sistema.

---

## Mejoras Implementadas en la Semana 12

Con el objetivo de optimizar el rendimiento del sistema, se incorporaron estructuras auxiliares utilizando diccionarios.

### Diccionarios implementados

#### productos_por_codigo

Permite localizar productos de forma inmediata utilizando el código del producto como clave.

```python
productos_por_codigo = {
    producto.codigo: producto
}
```

#### usuarios_por_id

Permite buscar usuarios rápidamente mediante su identificación.

```python
usuarios_por_id = {
    usuario.identificacion: usuario
}
```

#### ventas_por_usuario

Permite consultar directamente las ventas asociadas a un usuario sin recorrer toda la colección de ventas.

```python
ventas_por_usuario = {
    usuario_id: [ventas]
}
```

---

## Colecciones Utilizadas

### Listas

Las listas continúan siendo utilizadas para:

- Almacenar productos.
- Almacenar usuarios.
- Almacenar ventas.
- Recorrer y listar información.
- Persistir datos en archivos JSON.

### Diccionarios

Los diccionarios se utilizan para:

- Optimizar búsquedas por clave.
- Mejorar consultas frecuentes.
- Reducir recorridos innecesarios sobre las listas.

---

## Reconstrucción de Índices

Al iniciar el programa se cargan los datos desde los archivos JSON y posteriormente se reconstruyen los índices auxiliares en memoria.

Esto garantiza que las búsquedas optimizadas continúen funcionando correctamente después de cerrar y volver a ejecutar la aplicación.

---

## Persistencia de Datos

La información se almacena en los siguientes archivos:

- productos.json
- usuarios.json
- ventas.json

Los datos permanecen disponibles incluso después de cerrar el programa.

---

## Ejecución del Programa

1. Abrir una terminal.
2. Ubicarse en la carpeta del proyecto.
3. Ejecutar:

```bash
python main.py
```

4. Utilizar el menú principal para registrar productos, usuarios y ventas.

---

## Pruebas Realizadas

Se realizaron las siguientes pruebas para verificar el correcto funcionamiento del sistema:

- Registro de productos.
- Registro de usuarios.
- Búsqueda de productos por código.
- Búsqueda de usuarios por identificación.
- Registro de ventas.
- Consulta de ventas por usuario.
- Actualización automática del stock.
- Recuperación de datos desde archivos JSON.
- Reconstrucción de índices después de reiniciar la aplicación.

---

## Tecnologías Utilizadas

- Python 3
- Programación Orientada a Objetos (POO)
- Archivos JSON
- Listas
- Diccionarios
- Arquitectura modular

---

## Autor

Alex Toaquiza

