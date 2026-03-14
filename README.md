# Sistema de Gestión de Inventario y Pedidos

Este proyecto es una implementación en Python de un sistema de gestión de inventario y pedidos, diseñado utilizando el paradigma de programación modular, arreglos unidimensionales  y tipos abstractos de datos.

## Características Principales

El sistema cumple con el ciclo de vida completo de los datos :
1. **Crear (Registrar):** Permite añadir nuevos registros dinámicamente al arreglo.
2. **Leer (Mostrar):** Itera sobre el arreglo unidimensional para imprimir una tabla formateada y legible con los datos y sus respectivos índices.
3. **Actualizar (Editar):** Permite acceder directamente a una posición de memoria del arreglo a través de su índice (`ID`) para modificar sus atributos.
4. **Eliminar (Delete):** Extrae un elemento del arreglo y reorganiza la estructura de datos para evitar espacios vacíos en memoria.

## Arquitectura y Escalabilidad

- **Módulos Claros:** Cada operación se maneja mediante una función pura aislada (`registrar_producto`, `mostrar_inventario`, etc.) que recibe la estructura de datos como parámetro. Esto hace que el código sea altamente testeable y mantenible.
- **Estructura de Datos:** Se utiliza un arreglo unidimensional (`lista` en Python) que almacena `diccionarios`. Esto permite que la aplicación sea fácilmente escalable si en un futuro se desea agregar persistencia en bases de datos JSON o SQL.
- **Validación de Errores:** Se implementaron bloques `try-except` para evitar el colapso del sistema ante entradas incorrectas del usuario, protegiendo la integridad del ciclo `while` principal.

## Capturas de Pantalla (Ejecución del Programa)

  ![Mostrar Inventario](Captura%20de%20pantalla%202026-03-14%20094339.png)

  ![Registrar y Editar](Captura%20de%20pantalla%202026-03-14%20094744.png)

  ![Eliminar y Errores](Captura%20de%20pantalla%202026-03-14%20094756.png)

  ![Prueba extra](Captura%20de%20pantalla%202026-03-14%20094804.png)
