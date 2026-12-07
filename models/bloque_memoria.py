class BloqueMemoria:
    def __init__(self, direccion_inicio, tamano, pid_propietario=None):
        self.direccion_inicio = direccion_inicio
        self.tamano = tamano
        self.pid_propietario = pid_propietario

    def esta_libre(self):
        return self.pid_propietario is None

    def ocupar(self, pid):
        self.pid_propietario = pid

    def liberar(self):
        self.pid_propietario = None

    def direccion_fin(self):
        return self.direccion_inicio + self.tamano

    def __str__(self):
        estado = "LIBRE" if self.esta_libre() else f"PID {self.pid_propietario}"
        return f"[{self.direccion_inicio}-{self.direccion_fin()}) {self.tamano} KB {estado}"