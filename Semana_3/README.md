# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Gutierres Vargas Wagner Francisco

---

## Descripción de los programas desarrollados

Este repositorio contiene dos soluciones en Python para un mismo problema: registrar y mostrar la información básica de una mascota (nombre, especie y edad).

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**
   Resuelve el problema utilizando únicamente variables y funciones independientes (`registrar_mascota` y `mostrar_informacion`), sin el uso de clases ni objetos. Los datos se solicitan al usuario por teclado y se pasan como parámetros entre funciones para ser mostrados en consola.

2. **Programación Orientada a Objetos (`programacion_poo/`):**
   Divide la solución en dos archivos: `mascota.py`, donde se define la clase `Mascota` con sus atributos (`nombre`, `especie`, `edad`) y métodos (`mostrar_informacion()` y `hacer_sonido()`), y `main.py`, donde se importan la clase, se instancian al menos dos objetos y se ejecutan sus métodos.

---

## Reflexión sobre las diferencias encontradas

Al desarrollar ambas versiones del mismo sistema, se evidencian diferencias claras en la forma de estructurar y mantener el código:

* **Organización de los datos:** En la programación tradicional, los datos de la mascota existen como variables sueltas que deben enviarse manualmente de una función a otra. En la POO, los datos y las acciones que los manipulan están encapsulados dentro de un mismo objeto (`Mascota`), lo que mantiene la información ordenada y coherente.
* **Escalabilidad y reutilización:** Si se quisiera registrar diez mascotas en el enfoque tradicional, habría que gestionar múltiples variables o listas externas, volviendo el código más propenso a errores. Con la POO, basta con crear nuevas instancias de la clase `Mascota` para manejar cada registro de forma independiente y limpia.
* **Modularidad:** Separar la definición de la clase (`mascota.py`) de la lógica de ejecución (`main.py`) facilita la lectura, el mantenimiento y el crecimiento futuro del proyecto, algo que resulta más complejo en un enfoque puramente estructurado.

---

## Estructura del repositorio

```text
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
