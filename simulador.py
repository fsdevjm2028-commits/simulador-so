import os

from models.bloque_memoria import BloqueMemoria
from models.nodo_archivo import NodoArchivo
from models.proceso import Proceso
from models.registro_log import RegistroLog
from structures.arbol_abb import ArbolABB
from structures.arbol_general import ArbolGeneral
from structures.cola_circular import ColaCircular
from structures.excepciones import EstructuraLlenaError
from structures.lista_ligada import ListaLigada
from structures.matriz import Matriz
from structures.pila import Pila
from algorithms.archivo_auditoria import agregar_registro, leer_registros, ordenar_archivo
from algorithms.busqueda import buscar_en_archivo, contar_registros
from algorithms.ordenamiento import ordenar_por_mezcla

QUANTUM = 3
MEMORIA_TOTAL_KB = 1024
MAX_PROCESOS = 10
MAX_QUANTUMS = 24
CAPACIDAD_PILA = 5
CARPETA_DATOS = "data"
RUTA_AUDITORIA = "data/auditoria_sistema.txt"


class SimuladorSO:
    def __init__(self):
        self.cola_listos = ColaCircular(MAX_PROCESOS)
        self.memoria = ListaLigada()
        self.memoria.insertar_al_final(BloqueMemoria(0, MEMORIA_TOTAL_KB))
        self.indice_procesos = ArbolABB()
        self.sistema_archivos = ArbolGeneral(NodoArchivo("raiz", True))
        self.pila_llamadas = Pila(CAPACIDAD_PILA)
        self.diagrama_ejecucion = Matriz(MAX_PROCESOS, MAX_QUANTUMS)
        self.quantums_ejecutados = 0
        self.procesos_creados = 0
        self.reloj = 0
        self.preparar_auditoria()

    def preparar_auditoria(self):
        os.makedirs(CARPETA_DATOS, exist_ok=True)
        if not os.path.exists(RUTA_AUDITORIA):
            open(RUTA_AUDITORIA, "wb").close()
        self.reloj = contar_registros(RUTA_AUDITORIA)

    def registrar_evento(self, pid, evento):
        self.reloj += 1
        agregar_registro(RUTA_AUDITORIA, RegistroLog(self.reloj, pid, evento))

    def crear_proceso(self, nombre, prioridad, rafaga_total, memoria_requerida):
        if rafaga_total <= 0 or memoria_requerida <= 0:
            raise ValueError("La rafaga y la memoria deben ser mayores que cero")
        if self.procesos_creados == MAX_PROCESOS:
            raise ValueError("Se alcanzo el maximo de procesos de la sesion")
        nodo_bloque = self.memoria.buscar_primero(
            lambda bloque: bloque.esta_libre() and bloque.tamano >= memoria_requerida
        )
        if nodo_bloque is None:
            raise ValueError("Memoria insuficiente para el proceso")
        pid = self.procesos_creados + 1
        proceso = Proceso(pid, nombre, prioridad, rafaga_total, memoria_requerida)
        self.ocupar_bloque(nodo_bloque, proceso)
        self.procesos_creados = pid
        self.cola_listos.encolar(proceso)
        self.indice_procesos.insertar(proceso)
        self.registrar_evento(pid, "CREA")
        return proceso

    def ocupar_bloque(self, nodo_bloque, proceso):
        bloque = nodo_bloque.dato
        sobrante = bloque.tamano - proceso.memoria_requerida
        if sobrante > 0:
            bloque_sobrante = BloqueMemoria(bloque.direccion_inicio + proceso.memoria_requerida, sobrante)
            self.memoria.insertar_despues(nodo_bloque, bloque_sobrante)
            bloque.tamano = proceso.memoria_requerida
        bloque.ocupar(proceso.pid)

    def liberar_memoria(self, pid):
        nodo_bloque = self.memoria.buscar_primero(lambda bloque: bloque.pid_propietario == pid)
        if nodo_bloque is not None:
            nodo_bloque.dato.liberar()
            self.fusionar_bloques_libres()

    def fusionar_bloques_libres(self):
        actual = self.memoria.cabeza
        while actual is not None and actual.siguiente is not None:
            if actual.dato.esta_libre() and actual.siguiente.dato.esta_libre():
                actual.dato.tamano += actual.siguiente.dato.tamano
                self.memoria.eliminar_despues(actual)
            else:
                actual = actual.siguiente

    def finalizar_proceso(self, proceso):
        self.liberar_memoria(proceso.pid)
        self.indice_procesos.eliminar(proceso.pid)
        self.registrar_evento(proceso.pid, "FIN")

    def simular_subrutinas(self, proceso, cantidad_llamadas):
        for nivel in range(1, cantidad_llamadas + 1):
            self.pila_llamadas.apilar(f"{proceso.nombre}.subrutina_{nivel}")
        while not self.pila_llamadas.esta_vacia():
            self.pila_llamadas.desapilar()

    def tiene_procesos_en_cola(self):
        return not self.cola_listos.esta_vacia()

    def ejecutar_planificador(self):
        self.diagrama_ejecucion = Matriz(MAX_PROCESOS, MAX_QUANTUMS)
        quantum_actual = 0
        while self.tiene_procesos_en_cola() and quantum_actual < MAX_QUANTUMS:
            proceso = self.cola_listos.desencolar()
            tiempo_usado = proceso.ejecutar_quantum(QUANTUM)
            self.simular_subrutinas(proceso, tiempo_usado)
            self.diagrama_ejecucion.asignar(proceso.pid - 1, quantum_actual, tiempo_usado)
            self.registrar_evento(proceso.pid, "EJECUTA")
            if proceso.ha_terminado():
                self.finalizar_proceso(proceso)
            else:
                self.cola_listos.encolar(proceso)
            quantum_actual += 1
        self.quantums_ejecutados = quantum_actual
        return quantum_actual

    def construir_diagrama(self):
        encabezado = "       " + "".join(
            f"Q{numero}".rjust(4) for numero in range(1, self.quantums_ejecutados + 1)
        )
        lineas = [encabezado]
        for pid in range(1, self.procesos_creados + 1):
            celdas = ""
            for columna in range(self.quantums_ejecutados):
                valor = self.diagrama_ejecucion.obtener(pid - 1, columna)
                celdas += ".".rjust(4) if valor is None else str(valor).rjust(4)
            lineas.append(f"PID {pid:>3}" + celdas)
        return lineas

    def demostrar_pila(self, profundidad):
        lineas = []
        try:
            for nivel in range(1, profundidad + 1):
                self.pila_llamadas.apilar(f"llamada_{nivel}")
                lineas.append(f"Apilada llamada_{nivel}")
        except EstructuraLlenaError as error:
            lineas.append(str(error))
        while not self.pila_llamadas.esta_vacia():
            lineas.append(f"Desapilada {self.pila_llamadas.desapilar()}")
        return lineas

    def mapa_memoria(self):
        return [str(nodo.dato) for nodo in self.memoria.nodos()]

    def procesos_activos(self):
        return self.indice_procesos.recorrer_inorden()

    def buscar_proceso(self, pid):
        return self.indice_procesos.buscar(pid)

    def ordenar_procesos(self, criterio):
        procesos = self.indice_procesos.recorrer_inorden()
        if criterio == "prioridad":
            return ordenar_por_mezcla(procesos, lambda proceso: proceso.prioridad)
        if criterio == "memoria":
            return ordenar_por_mezcla(procesos, lambda proceso: proceso.memoria_requerida)
        raise ValueError("Criterio de ordenamiento desconocido")

    def crear_elemento(self, nombre_padre, nombre, es_carpeta, tamano):
        if self.sistema_archivos.buscar(nombre) is not None:
            raise ValueError("Ya existe un elemento con ese nombre")
        nodo_padre = self.sistema_archivos.buscar(nombre_padre)
        if nodo_padre is None:
            raise ValueError("La carpeta contenedora no existe")
        self.sistema_archivos.agregar_hijo(nodo_padre, NodoArchivo(nombre, es_carpeta, tamano))

    def listar_archivos(self):
        return self.sistema_archivos.listar_preorden()

    def tamano_de(self, nombre):
        nodo = self.sistema_archivos.buscar(nombre)
        if nodo is None:
            raise ValueError("No existe el elemento")
        return self.sistema_archivos.calcular_tamano(nodo)

    def eliminar_elemento(self, nombre_padre, nombre):
        nodo_padre = self.sistema_archivos.buscar(nombre_padre)
        if nodo_padre is None:
            raise ValueError("La carpeta contenedora no existe")
        espacio_liberado = self.sistema_archivos.eliminar(nodo_padre, nombre)
        if espacio_liberado is None:
            raise ValueError("No existe el elemento dentro de esa carpeta")
        return espacio_liberado

    def cantidad_eventos(self):
        return contar_registros(RUTA_AUDITORIA)

    def buscar_evento(self, marca_tiempo):
        return buscar_en_archivo(RUTA_AUDITORIA, marca_tiempo)

    def auditoria_por_pid(self):
        registros = leer_registros(RUTA_AUDITORIA)
        return ordenar_por_mezcla(registros, lambda registro: registro.pid)

    def reordenar_auditoria(self):
        ordenar_archivo(RUTA_AUDITORIA)