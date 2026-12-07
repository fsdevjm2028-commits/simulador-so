from structures.excepciones import EstructuraVaciaError, EstructuraLlenaError

class ColaCircular:
    def __init__(self, capacidad):
        self.capacidad =capacidad
        self.elementos = [None] * capacidad
        self.indice_frente = 0
        self.cantidad = 0

    def esta_vacia(self):
        return self.cantidad == 0

    def esta_llena(self):
        return self.cantidad == self.capacidad

    def encolar(self, elemento):
        if self.esta_llena():
            raise EstructuraLlenaError("Desbordamiento: la cola esta llena")
        indice_final = (self.indice_frente + self.cantidad) % self.capacidad
        self.elementos[indice_final] = elemento
        self.cantidad += 1

    def desencolar(self):
        if self.esta_vacia():
            raise EstructuraVaciaError("Subdesbordamiento: la cola esta vacia")
        elemento = self.elementos[self.indice_frente]
        self.elementos[self.indice_frente] = None
        self.indice_frente = (self.indice_frente + 1) % self.capacidad
        self.cantidad -= 1
        return elemento

    def ver_frente(self):
        if self.esta_vacia():
            raise EstructuraVaciaError("La cola esta vacia")
        return self.elementos[self.indice_frente]