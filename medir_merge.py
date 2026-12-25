"""Evidencia empírica: comparaciones de Merge Sort frente a n·log2(n)."""
import math
import random

from merge_sort import merge_sort

random.seed(1)
print(f"{'n':>8} {'comparaciones':>14} {'n*log2(n)':>12}")
for n in (50, 100, 1000, 10000, 100000):
    llamadas = 0

    def clave(x):
        global llamadas
        llamadas += 1
        return x

    datos = list(range(n))
    random.shuffle(datos)
    merge_sort(datos, clave)
    print(f"{n:>8} {llamadas // 2:>14} {n * math.log2(n):>12.0f}")
