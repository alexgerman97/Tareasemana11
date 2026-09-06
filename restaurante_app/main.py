from modelos.producto import Producto
from modelos.usuario import Usuario

from servicios.restaurante import Restaurante
from servicios.archivo_servicio import ArchivoServicio


restaurante = Restaurante()
archivo = ArchivoServicio()

restaurante.productos = archivo.cargar_productos()
restaurante.usuarios = archivo.cargar_usuarios()
restaurante.ventas = archivo.cargar_ventas()

restaurante.reconstruir_indices()

while True:

    print("\n===== RESTAURANTE APP =====")
    print("1. Registrar producto")
    print("2. Registrar usuario")
    print("3. Buscar producto")
    print("4. Buscar usuario")
    print("5. Realizar venta")
    print("6. Ver ventas usuario")
    print("7. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":

        codigo = input("Código: ")
        nombre = input("Nombre: ")
        categoria = input("Categoría: ")
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))

        producto = Producto(
            codigo,
            nombre,
            categoria,
            precio,
            stock
        )

        if restaurante.registrar_producto(producto):

            archivo.guardar_productos(
                restaurante.productos
            )

            print("Producto registrado")

        else:
            print("Código ya existe")

    elif opcion == "2":

        identificacion = input("Identificación: ")
        nombre = input("Nombre: ")
        correo = input("Correo: ")

        usuario = Usuario(
            identificacion,
            nombre,
            correo
        )

        if restaurante.registrar_usuario(usuario):

            archivo.guardar_usuarios(
                restaurante.usuarios
            )

            print("Usuario registrado")

        else:
            print("Usuario ya existe")

    elif opcion == "3":

        codigo = input("Código: ")

        producto = restaurante.buscar_producto(
            codigo
        )

        print(producto)

    elif opcion == "4":

        identificacion = input("Identificación: ")

        usuario = restaurante.buscar_usuario(
            identificacion
        )

        print(usuario)

    elif opcion == "5":

        codigo = input("Código producto: ")
        usuario = input("Identificación usuario: ")
        cantidad = int(input("Cantidad: "))

        if restaurante.vender_producto(
            codigo,
            usuario,
            cantidad
        ):

            archivo.guardar_ventas(
                restaurante.ventas
            )

            archivo.guardar_productos(
                restaurante.productos
            )

            print("Venta realizada")

        else:
            print("No se pudo realizar")

    elif opcion == "6":

        identificacion = input(
            "Identificación usuario: "
        )

        ventas = restaurante.obtener_ventas_usuario(
            identificacion
        )

        for venta in ventas:
            print(venta)

    elif opcion == "7":

        break