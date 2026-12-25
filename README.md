# Banco UV: análisis y estructuras

Proyecto final de Análisis y Diseño de Algoritmos (Universidad del Valle).
Banco educativo en Python 3 con SQLite y una lista doblemente enlazada.

## Cómo ejecutarlo

Solo se necesita Python 3 (no hay que instalar librerías).

Windows:

    python main.py

Mac:

    python3 main.py

La base de datos `db/banco.db` se crea sola la primera vez, con 50 clientes.
Para reiniciarla: `python db/crear_bd.py`.

## Archivos

| Archivo | Contenido |
|---|---|
| `main.py` | Menú principal |
| `lista_doble.py` | Nodos y lista doblemente enlazada |
| `base_datos.py` | Operaciones con SQLite |
| `busquedas.py` | Búsqueda lineal y binaria |
| `merge_sort.py` | Merge Sort propio y CSV |
| `db/` | Script y SQL de la base de datos |
| `salida/` | CSV generado |

## Complejidades

| Algoritmo | ¿DyV? | Recurrencia | Mejor | Peor | Θ global |
|---|---|---|---|---|---|
| Búsqueda lineal | No | T(n) = T(n-1) + c | Ω(1) | O(n) | No |
| Búsqueda binaria | Sí | T(n) = T(n/2) + Θ(1) | Ω(1) | O(log n) | No |
| Merge Sort | Sí | T(n) = 2T(n/2) + Θ(n) | Ω(n log n) | O(n log n) | Θ(n log n) |
| Recorrer lista doble | No | T(n) = T(n-1) + c | Ω(n) | O(n) | Θ(n) |

### Teorema Maestro, T(n) = a·T(n/b) + f(n)

- Búsqueda binaria (peor caso): a = 1, b = 2, f(n) = Θ(1). Como n^(log₂1) = 1, es el caso 2: Θ(log n).
- Merge Sort: a = 2, b = 2, f(n) = Θ(n). Como n^(log₂2) = n, es el caso 2: Θ(n log n).
- La búsqueda lineal y el recorrido restan 1 en cada paso (no dividen), así que no aplica.

## Referencias

Basado en los ejercicios de clase del curso (esquema SQL, datos de ejemplo y lista doble).
