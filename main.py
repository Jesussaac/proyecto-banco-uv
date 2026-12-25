"""Banco UV - menú principal."""
import math
import sqlite3

import base_datos as bd
from busquedas import busqueda_binaria, busqueda_lineal, comparar_pasos
from merge_sort import exportar_clientes, merge_sort

MENU = """
============== BANCO UV ==============
1) Listar clientes adelante
2) Listar clientes atrás
3) Consultar cliente (búsqueda lineal)
4) Agregar cliente
5) Eliminar cliente
6) Buscar con búsqueda binaria
7) Ordenar con Merge Sort y exportar CSV
8) Depositar / retirar
9) Ver historial de movimientos
10) Comparar pasos (lineal vs binaria)
0) Salir"""


def consultar(lista):
    documento = input("Documento del cliente: ").strip()
    nodo, pasos = busqueda_lineal(lista, documento)
    print(f"Pasos: {pasos} (n = {lista.tamanio})")
    print(nodo.cliente if nodo else "No encontrado.")
    return nodo


def elegir_cuenta(lista):
    nodo = consultar(lista)
    if not nodo or not nodo.cliente.cuentas:
        return None
    cuentas = nodo.cliente.cuentas
    for i, c in enumerate(cuentas, 1):
        print(f"  {i}) {c.tipo} {c.numero} ${c.saldo:,.2f}")
    opcion = input("Número de la opción: ").strip()
    if opcion.isdecimal() and 1 <= int(opcion) <= len(cuentas):
        return cuentas[int(opcion) - 1]
    print("Opción inválida.")
    return None


def agregar(conn, lista):
    documento = input("Documento (solo números): ").strip()
    nombre = input("Nombre: ").strip()
    apellidos = input("Apellidos: ").strip()
    telefono = input("Teléfono: ").strip()
    correo = input("Correo: ").strip()
    numero = input("Número de cuenta: ").strip()
    tipo = input("Tipo (AHORROS/CORRIENTE): ").strip().upper()
    try:
        saldo = float(input("Saldo inicial: ").strip() or 0)
    except ValueError:
        saldo = -1
    if (not documento.isdecimal() or not nombre or not apellidos or not numero
            or tipo not in ("AHORROS", "CORRIENTE")
            or not math.isfinite(saldo) or saldo < 0):
        print("Datos inválidos. No se guardó nada.")
        return
    try:
        cliente = bd.insertar_cliente(conn, documento, nombre, apellidos,
                                      telefono, correo, numero, tipo, saldo)
    except sqlite3.IntegrityError:
        print("Ese documento o número de cuenta ya existe.")
        return
    lista.insertar_final(cliente)
    print("Cliente agregado:", cliente)


def eliminar(conn, lista):
    nodo = consultar(lista)
    if not nodo:
        return
    if input("¿Seguro que desea eliminarlo? (s/n): ").strip().lower() != "s":
        print("Eliminación cancelada.")
        return
    bd.borrar_cliente(conn, nodo.cliente.id)
    lista.eliminar(nodo)
    print("Cliente eliminado.")


def buscar_binaria(lista):
    documentos = merge_sort([c.documento for c in lista.adelante()])
    documento = input("Documento a buscar: ").strip()
    posicion, pasos = busqueda_binaria(documentos, documento)
    print(f"Pasos: {pasos} (n = {len(documentos)}, log2(n) = {math.log2(max(len(documentos), 1)):.2f})")
    print(f"Encontrado en la posición {posicion}." if posicion >= 0 else "No encontrado.")


def mover_dinero(conn, lista):
    cuenta = elegir_cuenta(lista)
    if not cuenta:
        return
    opcion = input("D = depositar, R = retirar: ").strip().upper()
    try:
        monto = float(input("Monto: ").strip())
    except ValueError:
        monto = 0
    if opcion not in ("D", "R") or not math.isfinite(monto) or monto <= 0:
        print("Operación inválida.")
    elif opcion == "R" and monto > cuenta.saldo:
        print("Fondos insuficientes.")
    else:
        bd.registrar_movimiento(conn, cuenta, "DEPOSITO" if opcion == "D" else "RETIRO", monto)
        print(f"Nuevo saldo: ${cuenta.saldo:,.2f}")


def ver_historial(conn, lista):
    cuenta = elegir_cuenta(lista)
    if not cuenta:
        return
    filas = bd.historial(conn, cuenta.id)
    for f in filas:
        print(f"{f['fecha']}  {f['tipo']:8}  ${f['monto']:,.2f}")
    if not filas:
        print("Sin movimientos.")


def main():
    conn = bd.conectar()
    lista = bd.cargar_lista(conn)
    print(f"Clientes cargados: {lista.tamanio}")
    while True:
        print(MENU)
        op = input("Opción: ").strip()
        if op in ("1", "2"):
            for cliente in (lista.adelante() if op == "1" else lista.atras()):
                print(cliente)
        elif op == "3":
            consultar(lista)
        elif op == "4":
            agregar(conn, lista)
        elif op == "5":
            eliminar(conn, lista)
        elif op == "6":
            buscar_binaria(lista)
        elif op == "7":
            ordenados, ruta = exportar_clientes(lista)
            for cliente in ordenados[:10]:
                print(cliente)
            print(f"... {len(ordenados)} clientes exportados a {ruta}")
        elif op == "8":
            mover_dinero(conn, lista)
        elif op == "9":
            ver_historial(conn, lista)
        elif op == "10":
            comparar_pasos()
        elif op == "0":
            break
        else:
            print("Opción no válida.")
    conn.close()


if __name__ == "__main__":
    main()
