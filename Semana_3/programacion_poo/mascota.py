# programacion_poo/mascota.py

class Mascota:
    """
    Clase que representa una mascota aplicando el concepto de abstracción.
    Agrupa sus atributos (datos) y métodos (comportamientos) en una sola unidad.
    """

    def __init__(self, nombre, especie, edad):
        """
        Método constructor: inicializa los atributos del objeto al crearse.
        """
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """
        Muestra los atributos de la mascota de forma organizada.
        """
        print("----------------------------------------")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} años")
        print("----------------------------------------")

    def hacer_sonido(self):
        """
        Simula el sonido característico de la mascota según su especie.
        """
        especie_lower = self.especie.lower()
        
        if especie_lower == "perro":
            sonido = "¡Guau, guau!"
        elif especie_lower == "gato":
            sonido = "¡Miau!"
        elif especie_lower == "ave" or especie_lower == "pájaro":
            sonido = "¡Pío, pío!"
        else:
            sonido = "hace un sonido característico."
            
        print(f"{self.nombre} ({self.especie}) dice: {sonido}\n")