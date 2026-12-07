from structures.nodo import Nodo
from structures.excepciones import EstructuraVaciaError

class ListaLigada:
    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def __len__(self):
        return self.tamano

    def esta_vacia(self):
        return self.cabeza is None

    def nodos(self):
        actual = self.cabeza
        while actual is not None:
            yield actual
            actual = actual.siguiente

    def insertar_al_inicio(self, dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.cabeza
        self.cabeza = nuevo_nodo
        self.tamano += 1

    def insertar_al_final(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo_nodo
        else:
            ultimo = self.cabeza
            while ultimo.siguiente is not None:
                ultimo = ultimo.siguiente
            ultimo.siguiente = nuevo_nodo
        self.tamano += 1

    def insertar_despues(self, nodo_referencia, dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = nodo_referencia.siguiente
        nodo_referencia.seguiente = nuevo_nodo
        self.tamano += 1

    def eliminar_al_inicio(self):
        if self.cabeza is None:
            raise EstructuraVaciaError("La lista esta vacia")
        nodo_eleminado = self.cabeza
        self.cabeza = nodo_eleminado.siguiente
        nodo_eleminado.siguiente = None
        self.tamano -= 1
        return nodo_eleminado.dato

    def eliminar_despues(self, nodo_anterior):
        nodo_eliminado = nodo_anterior.siguiente
        if nodo_eliminado is None:
            return None
        nodo_anterior.siguiente = nodo_eliminado.siguiente
        nodo_eliminado.siguiente = None
        self.tamano -= 1
        return nodo_eliminado.dato

    def buscar_primero(self, condicion):
        for nodo in self.nodos():
            if condicion(nodo.dato):
                return nodo
        return None