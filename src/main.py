def process_input(input_string):
    """
    Procesa la entrada proporcionada.

    :param input_string: Una cadena de texto a procesar.
    :type input_string: str

    :return: El resultado del procesamiento.
    :rtype: str

    :raises TypeError: Si el input no es una cadena.

    Ejemplos:
    >>> process_input("hola")
    'Hola'
    >>> process_input(123)
    Traceback (most recent call last):
        ...
    TypeError: El input debe ser una cadena.
    """
    if not isinstance(input_string, str):
        raise TypeError("El input debe ser una cadena.")

    return input_string.upper()