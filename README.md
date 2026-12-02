# Tarea Semana 2 - Programación Orientada a Objetos

**Autor:** Wagner Francisco Gutierres Vargas  
**Carrera:** Facultad de Tecnologías de la Información  
**Asignatura:** Técnicas de Programación / Programación Orientada a Objetos  

## ¿Qué hice en esta actividad?

Para esta tarea desarrollé un programa sencillo en Python usando Visual Studio Code con el objetivo de aplicar los conceptos básicos de la Programación Orientada a Objetos (POO) en un caso de la vida real. 

Elegí representar a un **Estudiante** mediante una clase que sirve como molde para registrar sus datos académicos y comprobar si aprueba o no el ciclo.

### Estructura del código (`Semana_2.py`)

* **Clase principal (`Estudiante`):** Define la estructura base para crear registros de estudiantes.
* **Atributos:** Configuré tres características principales dentro del constructor (`__init__`):
  * `nombre`: Nombre completo del estudiante.
  * `carrera`: Carrera a la que pertenece.
  * `promedio`: Calificación final obtenida.
* **Métodos:** Implementé dos acciones dentro de la clase:
  * `mostrar_informacion()`: Imprime en pantalla los datos completos del estudiante.
  * `verificar_estado()`: Evalúa si el promedio es mayor o igual a `7.0` para indicar si aprobó el ciclo o si debe rendir examen de recuperación.
* **Objetos creados:** Instancié dos objetos distintos a partir de la clase (`estudiante1` con mis propios datos y `estudiante2` con los datos de otro estudiante de ejemplo) y ejecuté sus métodos para verificar en la terminal que el programa funcionara correctamente.

## Cómo ejecutar el programa

1. Abrir el archivo `Semana_2.py` en Visual Studio Code o cualquier entorno compatible con Python.
2. Ejecutar en la terminal:
   ```bash
   python Semana_2.py
