"""Crea db/banco.db a partir de los scripts SQL (esquema + datos iniciales)."""
import sqlite3
from pathlib import Path

DIR = Path(__file__).resolve().parent
DB_PATH = DIR / "banco.db"


def crear_bd():
    conn = sqlite3.connect(DB_PATH)
    for archivo in ("banco_schema.sql", "banco_datos.sql"):
        conn.executescript((DIR / "sql" / archivo).read_text(encoding="utf-8"))
    conn.commit()
    conn.close()


if __name__ == "__main__":
    crear_bd()
    print("Base de datos creada:", DB_PATH)
