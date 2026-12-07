# programacion_poo/main.py

# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota


def main():
    """
    Función principal donde se crean los objetos (instancias) de la clase Mascota
    y se ejecutan sus métodos.
    """
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación de dos objetos de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 4)
    mascota2 = Mascota("Luna", "Gato", 2)

    # Ejecución de métodos para el primer objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    # Ejecución de métodos para el segundo objeto
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


# Punto de entrada del programa
if __name__ == "__main__":
    main()