class Cliente:
    """Representa a un cliente que realiza o consume un pedido."""

    def __init__(self, cedula: str, nombre: str, telefono: str):
        # Constructor con los datos personales y su lista vacía de pedidos
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.consumo = []

    def agregar_producto(self, producto):
        """Añade un objeto Producto a la lista de consumo del cliente."""
        self.consumo.append(producto)

    def calcular_total(self) -> float:
        """Calcula la suma total de los precios de los productos consumidos."""
        total = 0.0
        for item in self.consumo:
            total += item.precio
        return total

    def __str__(self) -> str:
        # Muestra el resumen del cliente y el monto total de su cuenta
        return f"Cliente: {self.nombre} (ID: {self.cedula}) | Tel: {self.telefono} | Total: ${self.calcular_total():.2f}"