"""Módulo B: lista doblemente enlazada de clientes."""
from dataclasses import dataclass, field


@dataclass
class Cuenta:
    id: int
    numero: str
    tipo: str      # AHORROS o CORRIENTE
    saldo: float


@dataclass
class Cliente:
    id: int
    documento: str
    nombre: str
    apellidos: str
    telefono: str = ""
    correo: str = ""
    cuentas: list = field(default_factory=list)

    def __str__(self):
        cuentas = ", ".join(f"{c.tipo} {c.numero}: ${c.saldo:,.2f}" for c in self.cuentas)
        return f"{self.documento} | {self.nombre} {self.apellidos} | {cuentas or 'sin cuentas'}"


class Nodo:
    def __init__(self, cliente):
        self.cliente = cliente
        self.anterior = None
        self.siguiente = None


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamanio = 0

    def insertar_final(self, cliente):
        nuevo = Nodo(cliente)
        if self.cola is None:            # lista vacía
            self.cabeza = self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamanio += 1

    def adelante(self):
        actual = self.cabeza
        while actual:
            yield actual.cliente
            actual = actual.siguiente

    def atras(self):
        actual = self.cola
        while actual:
            yield actual.cliente
            actual = actual.anterior

    def eliminar(self, nodo):
        if nodo.anterior:
            nodo.anterior.siguiente = nodo.siguiente
        else:                            # era la cabeza
            self.cabeza = nodo.siguiente
        if nodo.siguiente:
            nodo.siguiente.anterior = nodo.anterior
        else:                            # era la cola
            self.cola = nodo.anterior
        self.tamanio -= 1
