class Producto:
    def __init__(
        self,
        codigo,
        nombre,
        categoria,
        precio,
        stock
    ):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock

    def vender(self, cantidad):
        self.stock -= cantidad

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.precio,
            "stock": self.stock
        }

    def __str__(self):
        return f"{self.codigo} - {self.nombre} - ${self.precio} - Stock: {self.stock}"