from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta


class Restaurante:

    def __init__(self):

        self.productos = []
        self.usuarios = []
        self.ventas = []

        self.productos_por_codigo = {}
        self.usuarios_por_id = {}
        self.ventas_por_usuario = {}

    def reconstruir_indices(self):

        self.productos_por_codigo = {
            p.codigo: p
            for p in self.productos
        }

        self.usuarios_por_id = {
            u.identificacion: u
            for u in self.usuarios
        }

        self.ventas_por_usuario = {}

        for venta in self.ventas:

            if venta.usuario_id not in self.ventas_por_usuario:
                self.ventas_por_usuario[venta.usuario_id] = []

            self.ventas_por_usuario[venta.usuario_id].append(
                venta
            )

    def registrar_producto(self, producto):

        if producto.codigo in self.productos_por_codigo:
            return False

        self.productos.append(producto)
        self.productos_por_codigo[
            producto.codigo
        ] = producto

        return True

    def buscar_producto(self, codigo):

        return self.productos_por_codigo.get(codigo)

    def registrar_usuario(self, usuario):

        if usuario.identificacion in self.usuarios_por_id:
            return False

        self.usuarios.append(usuario)

        self.usuarios_por_id[
            usuario.identificacion
        ] = usuario

        return True

    def buscar_usuario(self, identificacion):

        return self.usuarios_por_id.get(
            identificacion
        )

    def vender_producto(
        self,
        codigo_producto,
        identificacion_usuario,
        cantidad
    ):

        usuario = self.buscar_usuario(
            identificacion_usuario
        )

        producto = self.buscar_producto(
            codigo_producto
        )

        if usuario is None:
            return False

        if producto is None:
            return False

        if producto.stock < cantidad:
            return False

        venta = Venta(
            usuario.identificacion,
            producto.codigo,
            cantidad
        )

        self.ventas.append(venta)

        if usuario.identificacion not in self.ventas_por_usuario:
            self.ventas_por_usuario[
                usuario.identificacion
            ] = []

        self.ventas_por_usuario[
            usuario.identificacion
        ].append(venta)

        producto.vender(cantidad)

        return True

    def obtener_ventas_usuario(
        self,
        identificacion
    ):

        return self.ventas_por_usuario.get(
            identificacion,
            []
        )