class Matriz: 
    def __init__(self, filas, columnas, valor_inicial=None):
        self.filas = filas
        self.columnas = columnas
        self.celdas = [[valor_inicial for _ in range(columnas)] for _ in range(filas)]

    def validar_posicion(self, fila, columna):
        if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
            raise IndexError(f"Posicion invalida: ({fila}, {columna})")

    def obtener(self, fila, columna):
            self.validar_posicion(fila, columna)
            return self.celdas[fila][columna]

    def asignar(self, fila, columna, valor):
            self.validar_posicion(fila, columna)
            self.celdas[fila][columna] = valor

    def __str__(self):
        lineas = []
        for fila in self.celdas:
            textos = ["." if valor is None else str(valor) for valor in fila]
            lineas.append(" ".join(texto.rjust(3) for texto in textos))
        return "\n".join(lineas)