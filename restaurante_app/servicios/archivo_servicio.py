import json

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class ArchivoServicio:
    def __init__(self) -> None:
        self.archivo_productos = "restaurante_app/datos/productos.json"
        self.archivo_usuarios = "restaurante_app/datos/usuarios.json"
        self.archivo_ventas = "restaurante_app/datos/ventas.json"

    # PRODUCTOS

    def guardar_productos(
        self,
        productos: list[Producto]
    ) -> None:

        try:
            datos = [
                producto.to_dict()
                for producto in productos
            ]

            with open(
                self.archivo_productos,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

        except PermissionError:
            print("Error al guardar productos.")

    def cargar_productos(self) -> list[Producto]:

        try:
            with open(
                self.archivo_productos,
                "r",
                encoding="utf-8"
            ) as archivo:

                datos = json.load(archivo)

            productos = []

            for item in datos:
                producto = Producto(
                    item["codigo"],
                    item["nombre"],
                    item["categoria"],
                    float(item["precio"]),
                    int(item["stock"])
                )

                productos.append(producto)

            return productos

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            return []

        except PermissionError:
            return []

    # USUARIOS

    def guardar_usuarios(
        self,
        usuarios: list[Usuario]
    ) -> None:

        try:
            datos = [
                usuario.to_dict()
                for usuario in usuarios
            ]

            with open(
                self.archivo_usuarios,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

        except PermissionError:
            print("Error al guardar usuarios.")

    def cargar_usuarios(self) -> list[Usuario]:

        try:
            with open(
                self.archivo_usuarios,
                "r",
                encoding="utf-8"
            ) as archivo:

                datos = json.load(archivo)

            usuarios = []

            for item in datos:
                usuario = Usuario(
                    item["identificacion"],
                    item["nombre"],
                    item["correo"]
                )

                usuarios.append(usuario)

            return usuarios

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            return []

        except PermissionError:
            return []

    # VENTAS

    def guardar_ventas(
        self,
        ventas: list[Venta]
    ) -> None:

        try:
            datos = [
                venta.to_dict()
                for venta in ventas
            ]

            with open(
                self.archivo_ventas,
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

        except PermissionError:
            print("Error al guardar ventas.")

    def cargar_ventas(self) -> list[Venta]:

        try:
            with open(
                self.archivo_ventas,
                "r",
                encoding="utf-8"
            ) as archivo:

                datos = json.load(archivo)

            ventas = []

            for item in datos:
                venta = Venta(
                    item["usuario_id"],
                    item["producto_codigo"],
                    int(item["cantidad"])
                )

                ventas.append(venta)

            return ventas

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            return []

        except PermissionError:
            return []