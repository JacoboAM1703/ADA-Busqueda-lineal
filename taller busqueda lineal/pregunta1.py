def busqueda_lineal_simple(lista, elemento):
    """
    Busca un elemento en una lista usando búsqueda lineal
    Args:
        lista: Lista de elementos
        elemento: Elemento a buscar
    Returns:
        int: Índice del elemento si se encuentra, -1 si no
    """
    for i in range(len(lista)):        # Recorremos toda la lista
        if lista[i] == elemento:       # Comparamos cada valor con el que buscamos
            return i                   # Si lo encuentra devuelve su posición
    return -1                          # Si no lo encuentra devuelve -1


# Pruebas
numeros = [64, 34, 25, 12, 22, 11, 90]
print(busqueda_lineal_simple(numeros, 25))  # Debe retornar 2
print(busqueda_lineal_simple(numeros, 99))  # Debe retornar -1


#readme  
# Este programa busca un nmero dentro de una lista de forma lineal es decir uno por uno desde el principio hasta el final

# Recorre la lista completa usando un ciclo for
# En cada vuelta compara elnumero actual con el que estamos buscando
# Si lo encuentra devuelve la posicion (indice)del numero
# Si termina de revisar toda la lista y no lo encuentra devuelve -1