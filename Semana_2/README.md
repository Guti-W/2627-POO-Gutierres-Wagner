# Tarea Semana 2: Introducción a la Programación Orientada a Objetos en Python

**Estudiante:** Wagner Francisco Gutierres Vargas  
**Carrera:** Facultad de Tecnologías de la Información  
**Archivo:** `Semana_2.py`

---

## Descripción del programa

Este programa implementa un ejemplo práctico de **Programación Orientada a Objetos (POO)** en Python mediante la creación de una clase `Estudiante`. El objetivo es modelar la información académica básica de un alumno y evaluar automáticamente su estado de aprobación según su promedio.

### Componentes principales

* **Clase `Estudiante`:** Plantilla que agrupa los atributos y comportamientos de cada alumno.
  * **Atributos (`__init__`):** `nombre`, `carrera` y `promedio`.
  * **Método `mostrar_informacion()`:** Imprime en consola los datos registrados del estudiante de forma organizada.
  * **Método `verificar_estado()`:** Evalúa si el promedio es mayor o igual a `7.0` para indicar si el estudiante ha aprobado el ciclo o si debe rendir examen de recuperación.
* **Instanciación de objetos:** Se crean dos objetos independientes (`estudiante1` y `estudiante2`) con datos distintos y se ejecutan sus métodos para comprobar ambos escenarios (aprobado y recuperación).

---

## Ejecución

Para ejecutar el programa, asegúrate de tener Python 3 instalado y corre el siguiente comando en la terminal:

```bash
python Semana_2.py
