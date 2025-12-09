# funciones relacionadas a las bases de datos con docstrings reescritos

import sqlite3
from utils.helpers import imprimir_error
from utils.config import BD_NAME, TABLE_NAME

def conectar_db() -> sqlite3.Connection:
    """
    Establece una conexión con la base de datos definida en la configuración.

    Returns:
        sqlite3.Connection: Objeto de conexión activo hacia la base de datos.
    """
    return sqlite3.connect(BD_NAME)


def inicializar_db() -> None:
    """
    Crea la tabla principal del sistema si todavía no existe.
    Esto garantiza que la estructura mínima esté disponible antes de operar.

    Returns:
        None
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f'''
            CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT
            )
            '''
            cursor.execute(sql)
            conn.commit()
    except sqlite3.Error as e:
        imprimir_error(f"No se pudo preparar la base de datos. {e}")


def registrar_producto(nombre: str, descripcion: str, cantidad: int, precio: float, categoria: str) -> bool:
    """
    Inserta un nuevo producto en la tabla, usando los datos proporcionados.

    Args:
        nombre (str): Nombre del producto.
        descripcion (str): Descripción opcional.
        cantidad (int): Cantidad inicial cargada.
        precio (float): Precio por unidad.
        categoria (str): Categoría asignada.

    Returns:
        bool: True si el producto fue guardado correctamente, False si ocurrió un error.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f"INSERT INTO {TABLE_NAME} (nombre, descripcion, cantidad, precio, categoria) VALUES (?,?,?,?,?)",
                (nombre, descripcion, cantidad, precio, categoria)
            )
            conn.commit()
            return True
    except sqlite3.Error as e:
        imprimir_error(f"Fallo al intentar guardar el producto. {e}")
        return False


def obtener_productos() -> list:
    """
    Recupera todos los registros almacenados en la base.

    Returns:
        list: Una lista con todas las filas encontradas; si ocurre un error, retorna una lista vacía.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME}")
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"No se pudieron obtener los datos. {e}")
        return []


def buscar_producto_id(id_prod: int):
    """
    Busca un producto puntual empleando su identificador único.

    Args:
        id_prod (int): ID del producto a consultar.

    Returns:
        tuple | None: La fila del producto si existe; None si no se halló o hubo error.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME} WHERE id = ?", (id_prod,))
            return cursor.fetchone()
    except sqlite3.Error as e:
        imprimir_error(f"No fue posible buscar el producto. {e}")
        return None


def buscar_producto_texto(termino: str) -> list:
    """
    Realiza una búsqueda flexible utilizando coincidencias parciales sobre nombre o categoría.

    Args:
        termino (str): Texto con el cual filtrar los resultados.

    Returns:
        list: Lista de productos que coinciden con el término indicado.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            query = f"SELECT * FROM {TABLE_NAME} WHERE nombre LIKE ? OR categoria LIKE ?"
            cursor.execute(query, (f"%{termino}%", f"%{termino}%"))
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Error al consultar coincidencias. {e}")
        return []


def actualizar_producto(id_prod: int, nombre: str, descripcion: str, cantidad: int, precio: float, categoria: str) -> bool:
    """
    Modifica un producto existente con los valores actualizados.

    Args:
        id_prod (int): Identificador del producto a editar.
        nombre (str): Nuevo nombre.
        descripcion (str): Nueva descripción.
        cantidad (int): Nueva cantidad.
        precio (float): Nuevo precio.
        categoria (str): Nueva categoría.

    Returns:
        bool: True si la modificación se aplicó correctamente, False en caso contrario.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"UPDATE {TABLE_NAME} SET nombre=?, descripcion=?, cantidad=?, precio=?, categoria=? WHERE id=?"
            cursor.execute(sql, (nombre, descripcion, cantidad, precio, categoria, id_prod))
            if cursor.rowcount > 0:
                conn.commit()
                return True
            return False
    except sqlite3.Error as e:
        imprimir_error(f"No se pudo actualizar el registro. {e}")
        return False


def eliminar_producto(id_prod: int) -> bool:
    """
    Borra un producto del inventario a partir de su ID.

    Args:
        id_prod (int): Identificador del producto a eliminar.

    Returns:
        bool: True si el producto existía y fue eliminado, False si no se encontró.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"DELETE FROM {TABLE_NAME} WHERE id = ?", (id_prod,))
            if cursor.rowcount > 0:
                conn.commit()
                return True
            return False
    except sqlite3.Error as e:
        imprimir_error(f"No se pudo eliminar el producto. {e}")
        return False


def reporte_bajo_stock(limite: int) -> list:
    """
    Obtiene una lista de productos cuya cantidad es menor o igual a un valor dado.

    Args:
        limite (int): Cantidad mínima usada como referencia.

    Returns:
        list: Productos que cumplen la condición.
    """
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME} WHERE cantidad <= ?", (limite,))
            return cursor.fetchall()
    except sqlite3.Error as e:
        imprimir_error(f"Hubo un problema generando el reporte. {e}")
        return []
