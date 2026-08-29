from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante
from servicios.archivo_servicio import ArchivoServicio


def main() -> None:
    restaurante = Restaurante()
    archivo = ArchivoServicio()

    restaurante.productos = archivo.cargar_productos()
    restaurante.usuarios = archivo.cargar_usuarios()
    restaurante.ventas = archivo.cargar_ventas()

    while True:
        print("\n===== RESTAURANTE APP =====")
        print("1. Registrar producto")
        print("2. Registrar usuario")
        print("3. Realizar venta")
        print("4. Listar productos")
        print("5. Listar usuarios")
        print("6. Consultar ventas por usuario")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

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
                print("Producto registrado.")
            else:
                print("El producto ya existe.")

        elif opcion == "2":
            identificacion = input(
                "Identificación: "
            )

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
                print("Usuario registrado.")
            else:
                print("Usuario ya existe.")

        elif opcion == "3":
            identificacion = input(
                "Identificación usuario: "
            )

            codigo = input(
                "Código producto: "
            )

            cantidad = int(
                input("Cantidad: ")
            )

            if restaurante.vender_producto(
                codigo,
                identificacion,
                cantidad
            ):
                archivo.guardar_ventas(
                    restaurante.ventas
                )

                archivo.guardar_productos(
                    restaurante.productos
                )

                print(
                    "Venta registrada correctamente."
                )

            else:
                print(
                    "No fue posible realizar la venta."
                )

        elif opcion == "4":
            for producto in restaurante.listar_productos():
                print(
                    producto.mostrar_informacion()
                )

        elif opcion == "5":
            for usuario in restaurante.listar_usuarios():
                print(
                    usuario.mostrar_informacion()
                )

        elif opcion == "6":
            identificacion = input(
                "Identificación usuario: "
            )

            ventas = restaurante.obtener_ventas_usuario(
                identificacion
            )

            if not ventas:
                print(
                    "No existen ventas para ese usuario."
                )

            else:
                for venta in ventas:
                    print(
                        venta.mostrar_informacion()
                    )

        elif opcion == "7":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()