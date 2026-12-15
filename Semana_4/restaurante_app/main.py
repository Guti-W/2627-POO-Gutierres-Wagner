# Importación de las clases desde sus respectivas carpetas y archivos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # 1. Crear el servicio principal del restaurante
    restaurante = Restaurante("El Rincón Costeño")

    # 2. Crear objetos de tipo Producto (platos y bebidas)
    plato1 = Producto("P01", "Encebollado Mixto", "Plato fuerte", 4.50)
    plato2 = Producto("P02", "Ceviche de Camarón", "Plato fuerte", 7.00)
    bebida1 = Producto("B01", "Jugo de Naranja", "Bebida", 1.50)

    # Marcar un plato como agotado para probar el control de disponibilidad
    plato2.cambiar_disponibilidad(False)

    # 3. Agregar los productos al menú del restaurante
    restaurante.agregar_producto(plato1)
    restaurante.agregar_producto(plato2)
    restaurante.agregar_producto(bebida1)

    # 4. Crear objetos de tipo Cliente y registrarlos en el sistema
    cliente1 = Cliente("0705123456", "Carlos Mendoza", "0991234567")
    cliente2 = Cliente("0706987654", "María Fernanda Ruiz", "0987654321")

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # 5. Mostrar el menú inicial en consola
    restaurante.mostrar_menu()

    # 6. Simular pedidos de los clientes
    print("\n--- REGISTRO DE PEDIDOS ---")
    restaurante.asignar_consumo("0705123456", "P01")
    restaurante.asignar_consumo("0705123456", "B01")
    restaurante.asignar_consumo("0706987654", "P02")  # Debe mostrar aviso de agotado

    # 7. Mostrar resumen final de clientes y estado del restaurante
    restaurante.mostrar_clientes()
    print(f"\nEstado general: {restaurante}")


if __name__ == "__main__":
    main()