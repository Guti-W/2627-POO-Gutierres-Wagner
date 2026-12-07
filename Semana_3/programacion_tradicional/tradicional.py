# programacion_tradicional/tradicional.py

def registrar_mascota():
    """
    Solicita al usuario los datos básicos de una mascota mediante teclado
    y los devuelve como variables independientes.
    """
    print("--- Registro de Mascota (Programación Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato, Ave): ")
    
    # Validación simple para asegurar que la edad sea un número entero
    while True:
        try:
            edad = int(input("Ingrese la edad en años: "))
            if edad >= 0:
                break
            else:
                print("Por favor, ingrese un número mayor o igual a 0.")
        except ValueError:
            print("Entrada no válida. Ingrese un número entero para la edad.")
            
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """
    Recibe los datos de la mascota como parámetros y los muestra
    en consola de forma organizada.
    """
    print("\n========================================")
    print("       INFORMACIÓN DE LA MASCOTA        ")
    print("========================================")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")
    print("========================================\n")


def main():
    """
    Función principal que coordina el flujo del programa.
    """
    # Captura de datos mediante la función de registro
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
    
    # Visualización de los datos registrados
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)


# Punto de entrada del programa
if __name__ == "__main__":
    main()