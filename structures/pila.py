from structures.excepciones import EstructuraLlenaError, EstructuraVaciaError

class Pila:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.elementos = [None] * capacidad
        self.tope = -1

    def esta_vacia(self):
        return self.tope == -1

    def esta_llena(self):
        return self.tope == self.capacidad - 1

    def cantidad(self):
        return self.tope + 1

    def apilar(self, elemento):
        if self.esta_llena():
            raise EstructuraLlenaError("Desbordamiento: la pila esta llena")
        self.tope += 1
        self.elementos[self.tope] = elemento

    def desapilar(self):
        if self.esta_vacia():
            raise EstructuraVaciaError("Subdesbordamiento: la pila esta vacia")
        elemento = self.elementos[self.tope]
        self.elementos[self.tope] = None
        self.tope -= 1
        return elemento

    def ver_tope(self):
        if self.esta_vacia():
            raise EstructuraVaciaError("La pila esta vacia")
        return self.elementos[self.tope]