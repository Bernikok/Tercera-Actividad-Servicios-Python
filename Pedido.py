class Pedido:
    def __init__(self, id, nombre_plato):
        self.id = id
        self.nombre_plato = nombre_plato

    def __str__(self):
        return f"Pedido {self.id}: {self.nombre_plato}"
