class NodoGeneral:
    def __init__(self, dato):
        self.dato = dato
        self.primer_hijo: "NodoGeneral | None" = None
        self.siguiente_hermano: "NodoGeneral | None" = None


class ArbolGeneral:
    def __init__(self, dato_raiz):
        self.raiz = NodoGeneral(dato_raiz)

    def agregar_hijo(self, nodo_padre, dato):
        if not nodo_padre.dato.es_carpeta:
            raise ValueError("No se puede agregar contenido dentro de un archivo")
        nuevo_nodo = NodoGeneral(dato)
        if nodo_padre.primer_hijo is None:
            nodo_padre.primer_hijo = nuevo_nodo
        else:
            ultimo = nodo_padre.primer_hijo
            while ultimo.siguiente_hermano is not None:
                ultimo = ultimo.siguiente_hermano
            ultimo.siguiente_hermano = nuevo_nodo
        return nuevo_nodo

    def buscar(self, nombre, nodo=None):
        if nodo is None:
            nodo = self.raiz
        if nodo.dato.nombre == nombre:
            return nodo
        hijo = nodo.primer_hijo
        while hijo is not None:
            encontrado = self.buscar(nombre, hijo)
            if encontrado is not None:
                return encontrado
            hijo = hijo.siguiente_hermano
        return None

    def listar_preorden(self, nodo=None, nivel=0):
        if nodo is None:
            nodo = self.raiz
        lineas = [" " * nivel + str(nodo.dato)]
        hijo = nodo.primer_hijo
        while hijo is not None:
            lineas.extend(self.listar_preorden(hijo, nivel + 1))
            hijo = hijo.siguiente_hermano
        return lineas

    def calcular_tamano(self, nodo):
        total_hijos = 0
        hijo = nodo.primer_hijo
        while hijo is not None:
            total_hijos += self.calcular_tamano(hijo)
            hijo = hijo.siguiente_hermano
        return total_hijos + nodo.dato.tamano

    def eliminar(self, nodo_padre, nombre):
        anterior = None
        actual = nodo_padre.primer_hijo
        while actual is not None and actual.dato.nombre != nombre:
            anterior = actual
            actual = actual.siguiente_hermano
        if actual is None:
            return None
        if anterior is None:
            nodo_padre.primer_hijo = actual.siguiente_hermano
        else:
            anterior.siguiente_hermano = actual.siguiente_hermano
        return self.liberar_subarbol(actual)

    def liberar_subarbol(self, nodo):
        espacio_liberado = 0
        hijo = nodo.primer_hijo
        while hijo is not None:
            siguiente_hijo = hijo.siguiente_hermano
            espacio_liberado += self.liberar_subarbol(hijo)
            hijo = siguiente_hijo
        espacio_liberado += nodo.dato.tamano
        nodo.primer_hijo = None
        nodo.siguiente_hermano = None
        return espacio_liberado