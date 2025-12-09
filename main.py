from utils.helpers import *
from utils import db_manager
import sys

def mostrar_tabla(productos: list) -> None:
    """
    Presenta una tabla en consola con la información de los productos.

    Args:
        productos (list): Lista de tuplas que representan productos obtenidos desde la base de datos.
    """
    if not productos:
        print("no se encontraron productos.")
        return

    print(f"{'ID':<5} {'NOMBRE':<20} {'CATEGORIA':<15} {'PRECIO':<10} {'CANTIDAD':<10}")
    print("-" * 65)

    for prod in productos:
        id_producto = prod[0]
        nombre = prod[1]
        categoria = prod[5]
        precio = prod[4]
        cantidad = prod[3]
        print(f"{id_producto:<5} {nombre[:18]:<20} {categoria[:13]:<15} ${precio:<9.2f} {cantidad:<10}")
    print("-" * 65)


def menu_registrar() -> None:
    """
    Muestra el formulario para agregar un nuevo producto y lo registra en la base.

    No recibe parámetros. Utiliza funciones de validación para obtener los datos.
    """
    imprimir_titulo("Registrar nuevo producto")
    nombre = validar_input_string("Ingresa el nombre: ")
    desc = validar_input_string("Ingresa la descripción (opcional): ")
    categ = validar_input_string("Ingresa la categoría: ")
    cantidad = validar_input_int("Cantidad inicial: ")
    precio = validar_input_float("Precio unitario: ")

    if db_manager.registrar_producto(nombre, desc, cantidad, precio, categ):
        imprimir_exito("Producto registrado correctamente.")


def menu_mostrar() -> None:
    """
    Recupera y despliega todos los productos almacenados.
    """
    imprimir_titulo("Listado de productos")
    productos = db_manager.obtener_productos()
    mostrar_tabla(productos)


def menu_actualizar() -> None:
    """
    Permite elegir un producto y modificar sus campos.

    La función solicita el ID del producto y luego ofrece editar sus atributos.
    """
    imprimir_titulo("Actualizar producto")
    menu_mostrar()
    id_prod = validar_input_int("Ingrese el ID del producto a modificar")
    producto_actual = db_manager.buscar_producto_id(id_prod)

    if not producto_actual:
        imprimir_error("Producto no encontrado.")
        return

    print(f"Editando: {producto_actual[1]}")
    print("Deja vacío el campo que no quieras modificar")

    nuevo_nombre = input(f"Nombre [{producto_actual[1]}]: ").strip() or producto_actual[1]
    nuevo_desc = input(f"Descripción [{producto_actual[2]}]: ").strip() or producto_actual[2]
    nuevo_cat = input(f"Categoría [{producto_actual[5]}]: ").strip() or producto_actual[5]

    cant_str = input(f"Cantidad [{producto_actual[3]}]: ").strip()
    nueva_cant = int(cant_str) if cant_str.isdigit() else producto_actual[3]

    precio_str = input(f"Precio [{producto_actual[4]}]: ").strip()
    nuevo_precio = float(precio_str) if precio_str else producto_actual[4]

    if db_manager.actualizar_producto(id_prod, nuevo_nombre, nuevo_desc, nueva_cant, nuevo_precio, nuevo_cat):
        imprimir_exito("Producto actualizado.")
    else:
        imprimir_error("No se pudo actualizar.")


def menu_eliminar() -> None:
    """
    Solicita un ID y elimina el producto correspondiente si existe.
    """
    imprimir_titulo("Eliminar Producto")
    menu_mostrar()

    id_prod = validar_input_int("ID del producto a eliminar")

    confirm = input(f"¿Seguro que desea eliminar el ID {id_prod}? (s/n): ").lower()

    if confirm == "s":
        if db_manager.eliminar_producto(id_prod):
            imprimir_exito("Producto Eliminado.")
        else:
            imprimir_error("No se encontró ese ID.")


def menu_buscar() -> None:
    """
    Menú de búsqueda que permite encontrar un producto por ID o por texto.
    """
    imprimir_titulo("Búsqueda de Productos")
    print("1. Buscar por ID")
    print("2. Buscar por Nombre o Categoría")
    opcion = input("Opción: ")

    match opcion:
        case "1":
            id_prod = validar_input_int("ID: ")
            res = db_manager.buscar_producto_id(id_prod)
            if res:
                mostrar_tabla([res])
            else:
                imprimir_error("No encontrado.")
        case "2":
            termino = validar_input_string("Término de búsqueda: ")
            res = db_manager.buscar_producto_texto(termino)
            mostrar_tabla(res)
        case _:
            imprimir_error("Opción inválida.")


def menu_reporte() -> None:
    """
    Genera un listado de productos cuyo stock es menor o igual al límite solicitado.
    """
    imprimir_titulo("Reporte BAJO STOCK")
    limite = validar_input_int("Ingrese el límite de cantidad: ")
    res = db_manager.reporte_bajo_stock(limite)

    if res:
        imprimir_exito(f"Se encontraron {len(res)} productos con stock menor o igual a {limite}")
        mostrar_tabla(res)
    else:
        imprimir_exito("Todos los productos superan el límite ingresado.")


def main() -> None:
    """
    Punto de entrada principal del sistema. Controla el menú interactivo.
    """
    db_manager.inicializar_db()

    while True:
        limpiar_pantalla()
        print("\n" + "─" * 50)
        print("          🛒 GESTIÓN DE INVENTARIO")
        print("─" * 50)
        print("┌────────────────────────────────────────────┐")
        print("│  📦   1.  Agregar Producto                 │")
        print("│  👁️    2.  Ver Todos                        │")
        print("│  ✏️    3.  Modificar                        │")
        print("│  ❌   4.  Eliminar                         │")
        print("│  🔎   5.  Buscar                           │")
        print("│  📈   6.  Reportes                         │")
        print("│  🚶   7.  Salir                            │")
        print("└────────────────────────────────────────────┘")
        print("─" * 50)

        opcion = input("\n Seleccione una opción entre el 1 y el 7: ").strip()

        match opcion:
            case "1":
                menu_registrar()
            case "2":
                menu_mostrar()
            case "3":
                menu_actualizar()
            case "4":
                menu_eliminar()
            case "5":
                menu_buscar()
            case "6":
                menu_reporte()
            case "7":
                print("¡Gracias por usar el sistema! 👋")
                sys.exit()
            case _:
                imprimir_error("Opción inválida.")

        if opcion != "7":
            input("\n Presione Enter para continuar...")


if __name__ == "__main__":
    main()