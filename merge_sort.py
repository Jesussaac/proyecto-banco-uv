"""Módulo D: Merge Sort propio (divide y vencerás) y exportación a CSV."""
import csv
from pathlib import Path

RUTA_CSV = Path(__file__).resolve().parent / "salida" / "clientes_ordenados.csv"


def merge_sort(datos, clave=lambda x: x):
    """Devuelve una lista nueva ordenada. T(n) = 2T(n/2) + Θ(n)."""
    if len(datos) <= 1:                      # caso base
        return datos[:]
    medio = len(datos) // 2                  # dividir
    izq = merge_sort(datos[:medio], clave)   # vencer
    der = merge_sort(datos[medio:], clave)
    return mezclar(izq, der, clave)          # combinar


def mezclar(izq, der, clave):
    resultado, i, j = [], 0, 0
    while i < len(izq) and j < len(der):
        if clave(izq[i]) <= clave(der[j]):
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


def sin_tildes(texto):
    """Para que 'Álvarez' quede junto a la A y no al final."""
    return texto.lower().translate(str.maketrans("áéíóúü", "aeiouu"))


def exportar_clientes(lista, ruta=RUTA_CSV):
    ordenados = merge_sort(list(lista.adelante()),
                           clave=lambda c: (sin_tildes(c.apellidos), sin_tildes(c.nombre)))
    ruta.parent.mkdir(exist_ok=True)
    with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
        w = csv.writer(archivo)
        w.writerow(["apellidos", "nombre", "documento", "telefono", "correo", "saldo_total"])
        for c in ordenados:
            w.writerow([c.apellidos, c.nombre, c.documento, c.telefono, c.correo,
                        f"{sum(cu.saldo for cu in c.cuentas):.2f}"])
    return ordenados, ruta
