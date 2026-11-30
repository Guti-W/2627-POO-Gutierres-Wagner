class Estudiante:
    # Saludos estimado docente, se presenta el siguiente codigo para la semana 2.
    def __init__(self, nombre, carrera, promedio):
        self.nombre = nombre
        self.carrera = carrera
        self.promedio = promedio

    # Muestra la información del estudiante
    def mostrar_informacion(self):
        print(f"Estudiante: {self.nombre} | Carrera: {self.carrera} | Promedio: {self.promedio}")

    # Evalúa si el estudiante aprueba con nota mínima 7.0
    def verificar_estado(self):
        if self.promedio >= 7.0:
            print(f"Estado: {self.nombre} ha APROBADO el ciclo.\n")
        else:
            print(f"Estado: {self.nombre} debe rendir examen de recuperación.\n")


# Creación de dos objetos diferentes a partir de la clase Estudiante
estudiante1 = Estudiante("Wagner Francisco Gutierres Vargas", "Facultad de Tecnologías de la Información", 9.0)
estudiante2 = Estudiante("Carlos Ruiz", "Facultad de Tecnologías de la Información", 6.4)

# Ejecución de los métodos para verificar el funcionamiento
estudiante1.mostrar_informacion()
estudiante1.verificar_estado()

estudiante2.mostrar_informacion()
estudiante2.verificar_estado()