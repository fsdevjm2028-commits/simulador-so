class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente: "Nodo | None" = None