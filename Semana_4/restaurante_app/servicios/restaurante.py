class Restaurante:
    """Gestiona el menú de productos, los clientes registrados y sus consumos."""

    def __init__(self, nombre: str):
        # Constructor con el nombre del restaurante y listas para almacenar objetos
        self.nombre = nombre
        self.menu = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Agrega un objeto Producto al menú del restaurante."""
        self.menu.append(producto)

    def registrar_cliente(self, cliente):
        """Registra un objeto Cliente en la lista del restaurante."""
        self.clientes.append(cliente)

    def asignar_consumo(self, cedula_cliente: str, codigo_producto: str):
        """Busca un cliente y un producto por su código y registra el pedido."""
        cliente_encontrado = None
        producto_encontrado = None

        # Buscar el cliente por su número de cédula
        for cliente in self.clientes:
            if cliente.cedula == cedula_cliente:
                cliente_encontrado = cliente
                break

        # Buscar el producto por su código
        for producto in self.menu:
            if producto.codigo == codigo_producto:
                producto_encontrado = producto
                break

        # Validar que ambos existan y que el producto esté disponible
        if cliente_encontrado is not None and producto_encontrado is not None:
            if producto_encontrado.disponible:
                cliente_encontrado.agregar_producto(producto_encontrado)
                print(f"Pedido registrado: {producto_encontrado.nombre} para {cliente_encontrado.nombre}")
            else:
                print(f"Aviso: El producto '{producto_encontrado.nombre}' está agotado.")
        else:
            print("Error: No se encontró el cliente o el producto indicado.")

    def mostrar_menu(self):
        """Muestra en consola todos los productos registrados en el menú."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.menu:
            print("No hay productos registrados.")
        for producto in self.menu:
            print(producto)

    def mostrar_clientes(self):
        """Muestra en consola los clientes registrados y el detalle de su consumo."""
        print(f"\n--- CLIENTES EN {self.nombre.upper()} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
        for cliente in self.clientes:
            print(cliente)
            for item in cliente.consumo:
                print(f"   • {item.nombre} (${item.precio:.2f})")

    def __str__(self) -> str:
        # Resumen general del estado del restaurante
        return f"Restaurante '{self.nombre}' | Productos en menú: {len(self.menu)} | Clientes: {len(self.clientes)}"