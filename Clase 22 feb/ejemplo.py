def busqueda_bunaria(lista: list[int], objetivo: int) -> int:
    """
    Busca un objetivo en una lista ordenada de enteros usando el algoritmo de búsqueda binaria.
    Args:
        lista: Lista de enteros ordenada!!!!.
        objetivo: Entero a buscar.
    Returns:
        Índice del objetivo en la lista, o -1 si no se encuentra.
    """
    izquierda, derecha = 0, len(lista) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1


print(busqueda_bunaria([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 7))
