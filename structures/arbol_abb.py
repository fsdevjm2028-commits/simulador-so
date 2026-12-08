class NodoABB:
    def __init__(self, proceso):
        self.proceso = proceso
        self.izquierdo: "NodoABB | None" = None
        self.derecho: "NodoABB | None" = None

class ArbolABB:
    def __init__(self):
        self.raiz: "NodoABB | None" = None
        self.cantidad = 0

    def __len__(self):
        return self.cantidad

    def insertar(self, proceso):
        self.raiz = self.insertar_en_subarbol(self.raiz, proceso)

    def insertar_en_subarbol(self, nodo, proceso):
        if nodo is None:
            self.cantidad += 1
            return NodoABB(proceso)
        if proceso.pid < nodo.proceso.pid:
            nodo.izquierdo = self.insertar_en_subarbol(nodo.izquierdo, proceso)
        elif proceso.pid > nodo.proceso.pid:
            nodo.derecho = self.insertar_en_subarbol(nodo.derecho, proceso)
        else:
            raise ValueError("PID duplicado")
        return nodo

    def buscar(self, pid):
        actual = self.raiz
        while actual is not None:
            if pid == actual.proceso.pid:
                return actual.proceso
            if pid < actual.proceso.pid:
                actual = actual.izquierdo
            else:
                actual = actual.derecho
        return None

    def eliminar(self, pid):
        self.raiz, proceso_eliminado = self.eliminar_en_subarbol(self.raiz, pid)
        return proceso_eliminado

    def eliminar_en_subarbol(self, nodo, pid):
        if nodo is None:
            return None, None
        if pid < nodo.proceso.pid:
            nodo.izquierdo, proceso_eliminado = self.eliminar_en_subarbol(nodo.izquierdo, pid)
            return nodo, proceso_eliminado
        if pid > nodo.proceso.pid:
            nodo.derecho, proceso_eliminado = self.eliminar_en_subarbol(nodo.derecho, pid)
            return nodo, proceso_eliminado
        proceso_eliminado = nodo.proceso
        if nodo.izquierdo is None:
            self.cantidad -= 1
            return nodo.derecho, proceso_eliminado
        if nodo.derecho is None:
            self.cantidad -= 1
            return nodo.izquierdo, proceso_eliminado
        sucesor = self.buscar_nodo_minimo(nodo.derecho)
        nodo.proceso = sucesor.proceso
        nodo.derecho, proceso_descartado = self.eliminar_en_subarbol(nodo.derecho, sucesor.proceso.pid)
        return nodo, proceso_eliminado

    def buscar_nodo_minimo(self, nodo):
        while nodo.izquierdo is not None:
            nodo = nodo.izquierdo
        return nodo

    def recorrer_inorden(self):
        procesos = []
        self.inorden_en_subarbol(self.raiz, procesos)
        return procesos

    def inorden_en_subarbol(self, nodo, procesos):
        if nodo is None:
            return
        self.inorden_en_subarbol(nodo.izquierdo, procesos)
        procesos.append(nodo.proceso)
        self.inorden_en_subarbol(nodo.derecho, procesos)