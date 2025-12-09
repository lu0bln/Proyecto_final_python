import os
from colorama import init, Fore, Style

init(autoreset=True)


def limpiar_pantalla() -> None:
    """Limpia la consola del sistema.

    Ejecuta el comando adecuado según el sistema operativo.

    Returns:
        None
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def imprimir_titulo(texto: str) -> None:
    """Muestra un título resaltado en pantalla.

    Args:
        texto (str): Texto a mostrar como encabezado.

    Returns:
        None
    """
    print(f"\n{Fore.MAGENTA}{Style.BRIGHT} === {texto.upper()} === {Style.RESET_ALL}")


def imprimir_error(texto: str) -> None:
    """Imprime un mensaje de error en color rojo.

    Args:
        texto (str): Mensaje de error.

    Returns:
        None
    """
    print(f"{Fore.RED}  {texto}{Style.RESET_ALL}")


def imprimir_exito(texto: str) -> None:
    """Imprime un mensaje de éxito en color verde.

    Args:
        texto (str): Mensaje a mostrar.

    Returns:
        None
    """
    print(f"{Fore.GREEN} {texto}{Style.RESET_ALL}")


def validar_input_string(prompt: str) -> str:
    """Solicita un texto obligatorio al usuario.

    Pide nuevamente si el campo está vacío.

    Args:
        prompt (str): Mensaje que se muestra al pedir el dato.

    Returns:
        str: Texto ingresado por el usuario.
    """
    while True:
        dato = input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL} ").strip()
        if dato:
            return dato
        imprimir_error("El campo no puede estar vacío")


def validar_input_float(prompt: str) -> float:
    """Pide un número decimal positivo al usuario.

    Repite la solicitud si el valor no es válido.

    Args:
        prompt (str): Texto mostrado al pedir el dato.

    Returns:
        float: Número ingresado.
    """
    while True:
        try:
            dato = float(input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL} "))
            if dato >= 0:
                return dato
            imprimir_error("El número tiene que ser positivo")
        except ValueError:
            imprimir_error("Ingrese un número válido")


def validar_input_int(prompt: str) -> int:
    """Pide un número entero positivo al usuario.

    Repite hasta que la entrada sea válida.

    Args:
        prompt (str): Texto mostrado como indicación.

    Returns:
        int: Número entero ingresado.
    """
    while True:
        try:
            dato = int(input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL} "))
            if dato >= 0:
                return dato
            imprimir_error("El número tiene que ser positivo")
        except ValueError:
            imprimir_error("Ingrese un número válido")