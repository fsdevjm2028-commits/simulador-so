class RegistroLog:
    LONGITUD_EVENTO = 20
    LONGITUD_LINEA = 33

    def __init__(self, marca_tiempo, pid, evento):
        self.marca_tiempo = marca_tiempo
        self.pid = pid
        self.evento = evento

    def a_linea(self):
        evento_ajustado = self.evento[:self.LONGITUD_EVENTO].ljust(self.LONGITUD_EVENTO)
        return f"{self.marca_tiempo:06d}|{self.pid:04d}|{evento_ajustado}\n"

    @staticmethod
    def desde_linea(linea):
        marca_tiempo, pid, evento = linea.rstrip("\n").split("|")
        return RegistroLog(int(marca_tiempo), int(pid), evento.rstrip())

    def __str__(self):
        return f"t={self.marca_tiempo} PID {self.pid}: {self.evento}" 