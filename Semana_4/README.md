# Sistema Básico de Gestión de Restaurante (POO en Python)

Proyecto modular desarrollado en Python aplicando los principios de la Programación Orientada a Objetos (modularidad, encapsulamiento y separación de responsabilidades).

## Estructura del Proyecto

```text
restaurante_app/
├── modelos/
│   ├── producto.py      # Clase Producto (atributos, disponibilidad y formato en texto)
│   └── cliente.py       # Clase Cliente (datos del comensal, consumo y cálculo de total)
├── servicios/
│   └── restaurante.py   # Clase Restaurante (gestión del menú, clientes y pedidos)
├── main.py              # Punto de entrada y pruebas del sistema en consola
└── README.md            # Documentación del proyecto