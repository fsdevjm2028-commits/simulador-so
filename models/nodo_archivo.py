class NodoArchivo:
    def __init__(self, nombre, es_carpeta=False, tamano=0):
        self.nombre = nombre
        self.es_carpeta = es_carpeta
        self.tamano = 0 if es_carpeta else tamano

    def __str__(self):
        if self.es_carpeta:
            return f"[{self.nombre}]"
        return f"{self.nombre} ({self.tamano} KB)"