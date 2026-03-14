"""
Sistema Básico de Gestión de Inventario y Pedidos
Implementación mediante Arreglos Unidimensionales (Listas) y Funciones.
"""

def registrar_producto(inventario):
    """
    (CREATE) - Añade un nuevo producto al final del arreglo unidimensional.
    """
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")
    nombre = input("Ingrese el nombre del producto o servicio: ")
    
    # Validación simple para asegurar que ingrese números
    try:
        cantidad = int(input("Ingrese la cantidad en stock: "))
        precio = float(input("Ingrese el precio unitario ($): "))
    except ValueError:
        print("[ ERROR] La cantidad y el precio deben ser valores numéricos.")
        return

    # Usamos un diccionario como 'Tipo Abstracto de Dato' dentro de nuestro arreglo
    nuevo_producto = {
        'nombre': nombre,
        'cantidad': cantidad,
        'precio': precio
    }
    
    inventario.append(nuevo_producto)
    print(f"[ ÉXITO] '{nombre}' registrado correctamente.")

def mostrar_inventario(inventario):
    """
    (READ) - Itera sobre el arreglo unidimensional para mostrar los datos.
    """
    print("\n--- INVENTARIO ACTUAL ---")
    if not inventario:
        print("[!] El inventario está vacío.")
        return

    # Formato de tabla para una mejor calidad de código visual
    print(f"{'ID':<4} | {'PRODUCTO / SERVICIO':<30} | {'STOCK':<6} | {'PRECIO':<8}")
    print("-" * 60)
    
    for i in range(len(inventario)):
        prod = inventario[i]
        # El índice 'i' sirve como identificador único para editar o eliminar
        print(f"{i:<4} | {prod['nombre']:<30} | {prod['cantidad']:<6} | ${prod['precio']:<8.2f}")
    print("-" * 60)

def editar_producto(inventario):
    """
    (UPDATE) - Accede a una posición específica del arreglo usando su índice para modificarla.
    """
    mostrar_inventario(inventario)
    if not inventario:
        return

    try:
        id_editar = int(input("\nIngrese el ID del producto que desea editar: "))
        
        # Validamos que el índice exista en el arreglo
        if 0 <= id_editar < len(inventario):
            print(f"Editando: {inventario[id_editar]['nombre']}")
            nuevo_nombre = input("Nuevo nombre (deje en blanco para no cambiar): ")
            nueva_cant = input("Nueva cantidad (deje en blanco para no cambiar): ")
            nuevo_precio = input("Nuevo precio (deje en blanco para no cambiar): ")

            if nuevo_nombre:
                inventario[id_editar]['nombre'] = nuevo_nombre
            if nueva_cant:
                inventario[id_editar]['cantidad'] = int(nueva_cant)
            if nuevo_precio:
                inventario[id_editar]['precio'] = float(nuevo_precio)
            
            print("[ ÉXITO] Producto actualizado correctamente.")
        else:
            print("[ ERROR] ID no encontrado en el arreglo.")
    except ValueError:
        print("[ ERROR] Entrada inválida. Debe usar el número de ID.")

def eliminar_producto(inventario):
    """
    (DELETE) - Elimina un elemento del arreglo unidimensional reorganizando los índices.
    """
    mostrar_inventario(inventario)
    if not inventario:
        return

    try:
        id_eliminar = int(input("\nIngrese el ID del producto que desea eliminar: "))
        
        if 0 <= id_eliminar < len(inventario):
            eliminado = inventario.pop(id_eliminar)
            print(f"[ ÉXITO] '{eliminado['nombre']}' fue eliminado del sistema.")
        else:
            print("[ ERROR] ID no encontrado.")
    except ValueError:
        print("[ERROR] Entrada inválida. Debe usar el número de ID.")

def menu_principal():
    """
    Procedimiento principal que controla el flujo del programa mediante un ciclo While.
    """
    # Nuestro arreglo unidimensional principal (actúa como base de datos en memoria)
    # Inicializamos con algunos datos de prueba útiles para un entorno técnico
    inventario_flare = [
        {'nombre': 'Pasta Térmica Arctic MX-4', 'cantidad': 15, 'precio': 12.50},
        {'nombre': 'Limpieza Profunda PC', 'cantidad': 99, 'precio': 35.00},
        {'nombre': 'SSD M.2 NVMe 1TB', 'cantidad': 5, 'precio': 85.00}
    ]

    while True:
        print("\n" + "="*45)
        print("  SISTEMA DE GESTIÓN DE INVENTARIO Y PEDIDOS  ")
        print("="*45)
        print("1. Registrar nuevo producto/pedido")
        print("2. Mostrar inventario actual")
        print("3. Editar producto/pedido")
        print("4. Eliminar producto/pedido")
        print("5. Salir del sistema")
        print("="*45)
        
        opcion = input("Seleccione una opción (1-5): ")
        
        if opcion == '1':
            registrar_producto(inventario_flare)
        elif opcion == '2':
            mostrar_inventario(inventario_flare)
        elif opcion == '3':
            editar_producto(inventario_flare)
        elif opcion == '4':
            eliminar_producto(inventario_flare)
        elif opcion == '5':
            print("Guardando datos en memoria... Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("[ ERROR] Opción no válida. Por favor, intente de nuevo.")

# Punto de entrada del programa
if __name__ == "__main__":
    menu_principal()