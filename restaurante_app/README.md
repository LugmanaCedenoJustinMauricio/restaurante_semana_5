# Sistema de Gestión de Restaurante - Semana 5

**Estudiante:** Justin Lugmaña

## Descripción del Sistema
Este proyecto es un sistema básico de gestión para un restaurante desarrollado en Python. Permite administrar el menú de productos (platos y bebidas) y registrar a los clientes que visitan el local. El programa está diseñado utilizando los principios de la Programación Orientada a Objetos (POO), demostrando la creación de clases, objetos, importaciones y la interacción entre ellos a través de un servicio principal.

## Estructura del Proyecto
El proyecto sigue una arquitectura modular organizada de la siguiente manera:
- `modelos/`: Contiene las entidades base del sistema.
  - `producto.py`: Define la clase `Producto` con sus atributos específicos.
  - `cliente.py`: Define la clase `Cliente` con su información personal.
- `servicios/`: Contiene la lógica de administración.
  - `restaurante.py`: Define la clase `Restaurante` que almacena y gestiona listas de productos y clientes.
- `main.py`: Archivo principal donde se instancian los objetos y se ejecuta el programa en consola.

## Tipos de Datos Utilizados
En las clases se aplicaron los siguientes tipos de datos básicos y compuestos:
- `str` (texto): Utilizado para nombres de productos, nombres de clientes y correos electrónicos.
- `int` (entero): Utilizado para las calorías de los productos y los números de identificación (cédula).
- `float` (decimal): Utilizado para definir el precio exacto de los productos.
- `bool` (booleano): Utilizado para indicar si un producto está disponible para la venta o si un cliente tiene estado de "frecuente".
- `list` (lista): Tipo de dato compuesto utilizado en la clase `Restaurante` para almacenar los múltiples objetos de tipo `Producto` y `Cliente`.

## Reflexión
El uso de identificadores descriptivos (como usar `nombre_completo` en lugar de una simple `n` o un genérico `dato1`) es fundamental para que el código sea legible y se entienda por sí solo sin necesidad de explicaciones externas. Asimismo, asignar los tipos de datos adecuados garantiza que la información se procese correctamente. Finalmente, trabajar con listas dentro de un proyecto modular nos permite organizar el software fácilmente, manteniendo las responsabilidades divididas en distintos archivos, lo que es una buena práctica indispensable para proyectos más grandes en el futuro.