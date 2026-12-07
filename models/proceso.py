class Proceso:
    def __init__(self, pid, nombre, prioridad, rafaga_total, memoria_requerida):
        self.pid = pid
        self.nombre = nombre
        self.prioridad = prioridad
        self.rafaga_total = rafaga_total
        self.rafaga_restante = rafaga_total
        self.memoria_requerida = memoria_requerida

    def ejecutar_quantum(self, quantum):
        tiempo_usado = min(quantum, self.rafaga_restante)
        self.rafaga_restante -= tiempo_usado
        return tiempo_usado

    def ha_terminado(self):
        return self.rafaga_restante == 0

    def __str__(self):
        return (f"PID {self.pid} | {self.nombre} | prioridad{self.prioridad} | "
                f"restante {self.rafaga_restante}/{self.rafaga_total} | "
                f"RAM {self.memoria_requerida}")