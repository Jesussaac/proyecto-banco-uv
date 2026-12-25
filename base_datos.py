"""Módulo A: conexión y operaciones sobre SQLite."""
import sqlite3

from db.crear_bd import DB_PATH, crear_bd
from lista_doble import Cliente, Cuenta, ListaDoble


def conectar():
    if not DB_PATH.exists():
        crear_bd()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def cargar_lista(conn):
    """Pasa todos los clientes de la BD a una lista doblemente enlazada."""
    lista = ListaDoble()
    for fila in conn.execute("SELECT * FROM clientes ORDER BY id").fetchall():
        cliente = Cliente(fila["id"], fila["documento"], fila["nombre"],
                          fila["apellidos"], fila["telefono"] or "", fila["correo"] or "")
        for c in conn.execute("SELECT * FROM cuentas WHERE cliente_id = ? ORDER BY id",
                              (cliente.id,)):
            cliente.cuentas.append(Cuenta(c["id"], c["numero_cuenta"], c["tipo"], c["saldo"]))
        lista.insertar_final(cliente)
    return lista


def insertar_cliente(conn, documento, nombre, apellidos, telefono, correo,
                     numero, tipo, saldo):
    """Guarda cliente y cuenta juntos: si algo falla, no se guarda ninguno."""
    with conn:
        cur = conn.execute(
            "INSERT INTO clientes (documento, nombre, apellidos, telefono, correo) "
            "VALUES (?, ?, ?, ?, ?)", (documento, nombre, apellidos, telefono, correo))
        cliente_id = cur.lastrowid
        cur = conn.execute(
            "INSERT INTO cuentas (cliente_id, numero_cuenta, tipo, saldo) VALUES (?, ?, ?, ?)",
            (cliente_id, numero, tipo, saldo))
    cuenta = Cuenta(cur.lastrowid, numero, tipo, saldo)
    return Cliente(cliente_id, documento, nombre, apellidos, telefono, correo, [cuenta])


def borrar_cliente(conn, cliente_id):
    with conn:
        conn.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))


def registrar_movimiento(conn, cuenta, tipo, monto):
    nuevo = cuenta.saldo + monto if tipo == "DEPOSITO" else cuenta.saldo - monto
    with conn:
        conn.execute("UPDATE cuentas SET saldo = ? WHERE id = ?", (nuevo, cuenta.id))
        conn.execute("INSERT INTO movimientos (cuenta_id, tipo, monto) VALUES (?, ?, ?)",
                     (cuenta.id, tipo, monto))
    cuenta.saldo = nuevo


def historial(conn, cuenta_id):
    return conn.execute("SELECT fecha, tipo, monto FROM movimientos WHERE cuenta_id = ? "
                        "ORDER BY id", (cuenta_id,)).fetchall()
