"""Módulo C: búsqueda lineal y binaria, contando pasos."""
import math


def busqueda_lineal(lista, documento):
    """Recorre la lista doble nodo por nodo. Devuelve (nodo o None, pasos)."""
    pasos = 0
    actual = lista.cabeza
    while actual:
        pasos += 1
        if actual.cliente.documento == documento:
            return actual, pasos
        actual = actual.siguiente
    return None, pasos


def busqueda_binaria(arreglo, objetivo):
    """El arreglo debe estar ORDENADO. Devuelve (posición o -1, pasos)."""
    izq, der, pasos = 0, len(arreglo) - 1, 0
    while izq <= der:
        pasos += 1
        medio = (izq + der) // 2
        if arreglo[medio] == objetivo:
            return medio, pasos
        if arreglo[medio] < objetivo:
            izq = medio + 1          # se descarta la mitad izquierda
        else:
            der = medio - 1          # se descarta la mitad derecha
    return -1, pasos


def comparar_pasos():
    """Peor caso (el dato no existe) para distintos tamaños n."""
    from lista_doble import Cliente, ListaDoble

    print(f"\n{'n':>8} {'lineal':>8} {'binaria':>8} {'log2(n)':>8}")
    for n in (50, 100, 1000, 10000, 100000):
        lista, documentos = ListaDoble(), []
        for i in range(n):
            documentos.append(f"{i:08d}")
            lista.insertar_final(Cliente(i, documentos[i], "", ""))
        ausente = "99999999"
        _, lineal = busqueda_lineal(lista, ausente)
        _, binaria = busqueda_binaria(documentos, ausente)
        print(f"{n:>8} {lineal:>8} {binaria:>8} {math.log2(n):>8.2f}")
