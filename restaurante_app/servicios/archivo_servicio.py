import json

from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class ArchivoServicio:

    def __init__(self):

        self.archivo_productos = "restaurante_app/datos/productos.json"
        self.archivo_usuarios = "restaurante_app/datos/usuarios.json"
        self.archivo_ventas = "restaurante_app/datos/ventas.json"

    def guardar_productos(self, productos):

        datos = [p.to_dict() for p in productos]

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

    def cargar_productos(self):

        try:

            with open(
                self.archivo_productos,
                "r",
                encoding="utf-8"
            ) as archivo:

                datos = json.load(archivo)

            return [
                Producto(
                    d["codigo"],
                    d["nombre"],
                    d["categoria"],
                    d["precio"],
                    d["stock"]
                )
                for d in datos
            ]

        except:
            return []

    def guardar_usuarios(self, usuarios):

        datos = [u.to_dict() for u in usuarios]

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

    def cargar_usuarios(self):

        try:

            with open(
                self.archivo_usuarios,
                "r",
                encoding="utf-8"
            ) as archivo:

                datos = json.load(archivo)

            return [
                Usuario(
                    d["identificacion"],
                    d["nombre"],
                    d["correo"]
                )
                for d in datos
            ]

        except:
            return []

    def guardar_ventas(self, ventas):

        datos = [v.to_dict() for v in ventas]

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

    def cargar_ventas(self):

        try:

            with open(
                self.archivo_ventas,
                "r",
                encoding="utf-8"
            ) as archivo:

                datos = json.load(archivo)

            return [
                Venta(
                    d["usuario_id"],
                    d["producto_codigo"],
                    d["cantidad"]
                )
                for d in datos
            ]

        except:
            return []