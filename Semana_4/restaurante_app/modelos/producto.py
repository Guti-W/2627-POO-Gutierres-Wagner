class Producto:
    """Representa un plato, bebida o producto disponible en el restaurante."""

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float):
        # Constructor que inicializa los datos básicos del producto
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = True  # Todo producto nuevo inicia disponible

    def cambiar_disponibilidad(self, estado: bool):
        """Actualiza si el producto está disponible (True) o agotado (False)."""
        self.disponible = estado

    def __str__(self) -> str:
        # Devuelve una cadena legible al imprimir el objeto
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} | {estado}"