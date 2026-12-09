from simulador import SimuladorSO
from structures.excepciones import EstructuraLlenaError, EstructuraVaciaError


def leer_texto(mensaje):
    texto = input(mensaje).strip()
    while not texto:
        texto = input("No puede estar vacio. " + mensaje).strip()
    return texto


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un numero entero")


def mostrar_lineas(lineas):
    for linea in lineas:
        print(linea)


def crear_proceso(simulador):
    nombre = leer_texto("Nombre del proceso: ")
    prioridad = leer_entero("Prioridad (1 = mas urgente): ")
    rafaga_total = leer_entero("Rafaga total (unidades de tiempo): ")
    memoria_requerida = leer_entero("Memoria requerida (KB): ")
    proceso = simulador.crear_proceso(nombre, prioridad, rafaga_total, memoria_requerida)
    print("Proceso creado:", proceso)


def ejecutar_planificador(simulador):
    if not simulador.tiene_procesos_en_cola():
        print("No hay procesos en la cola de listos")
        return
    quantums = simulador.ejecutar_planificador()
    print(f"Simulacion terminada en {quantums} quantums")
    mostrar_lineas(simulador.construir_diagrama())
    if simulador.tiene_procesos_en_cola():
        print("Se alcanzo el limite de quantums: quedan procesos en cola")


def mostrar_procesos_activos(simulador):
    procesos = simulador.procesos_activos()
    if not procesos:
        print("No hay procesos activos")
    mostrar_lineas(procesos)


def buscar_proceso(simulador):
    proceso = simulador.buscar_proceso(leer_entero("PID a buscar: "))
    print(proceso if proceso is not None else "No existe un proceso activo con ese PID")


def ordenar_procesos(simulador):
    criterio = "prioridad" if leer_entero("Ordenar por 1) prioridad 2) memoria: ") == 1 else "memoria"
    procesos = simulador.ordenar_procesos(criterio)
    if not procesos:
        print("No hay procesos activos")
    mostrar_lineas(procesos)


def mostrar_memoria(simulador):
    mostrar_lineas(simulador.mapa_memoria())


def demostrar_pila(simulador):
    mostrar_lineas(simulador.demostrar_pila(leer_entero("Profundidad de llamadas: ")))


def menu_archivos(simulador):
    opcion = ""
    while opcion != "0":
        print("\n--- Sistema de archivos ---")
        print("1. Crear carpeta")
        print("2. Crear archivo")
        print("3. Listar jerarquia (Preorden)")
        print("4. Calcular tamano (Postorden)")
        print("5. Eliminar elemento")
        print("0. Volver")
        opcion = input("Opcion: ").strip()
        if opcion == "1":
            simulador.crear_elemento(leer_texto("Carpeta contenedora: "), leer_texto("Nombre: "), True, 0)
        elif opcion == "2":
            simulador.crear_elemento(
                leer_texto("Carpeta contenedora: "),
                leer_texto("Nombre: "),
                False,
                leer_entero("Tamano (KB): "),
            )
        elif opcion == "3":
            mostrar_lineas(simulador.listar_archivos())
        elif opcion == "4":
            print(simulador.tamano_de(leer_texto("Nombre: ")), "KB")
        elif opcion == "5":
            liberado = simulador.eliminar_elemento(leer_texto("Carpeta contenedora: "), leer_texto("Nombre: "))
            print(f"Eliminado, {liberado} KB liberados")
        elif opcion != "0":
            print("Opcion invalida")


def menu_auditoria(simulador):
    opcion = ""
    while opcion != "0":
        print("\n--- Auditoria ---")
        print(f"Eventos registrados: {simulador.cantidad_eventos()}")
        print("1. Buscar evento por marca de tiempo (busqueda binaria)")
        print("2. Ver eventos ordenados por PID")
        print("3. Reordenar archivo por marca de tiempo")
        print("0. Volver")
        opcion = input("Opcion: ").strip()
        if opcion == "1":
            registro = simulador.buscar_evento(leer_entero("Marca de tiempo: "))
            print(registro if registro is not None else "No existe ese evento")
        elif opcion == "2":
            mostrar_lineas(simulador.auditoria_por_pid())
        elif opcion == "3":
            simulador.reordenar_auditoria()
            print("Archivo reordenado")
        elif opcion != "0":
            print("Opcion invalida")


def mostrar_menu():
    print("\n=== Simulador de Sistema Operativo ===")
    print("1. Crear proceso")
    print("2. Ejecutar planificador Round-Robin")
    print("3. Mostrar procesos activos (ABB)")
    print("4. Buscar proceso por PID")
    print("5. Ordenar procesos por prioridad o memoria")
    print("6. Mostrar mapa de memoria")
    print("7. Sistema de archivos")
    print("8. Auditoria")
    print("9. Demostrar pila de llamadas")
    print("0. Salir")


def principal():
    simulador = SimuladorSO()
    acciones = {
        "1": crear_proceso,
        "2": ejecutar_planificador,
        "3": mostrar_procesos_activos,
        "4": buscar_proceso,
        "5": ordenar_procesos,
        "6": mostrar_memoria,
        "7": menu_archivos,
        "8": menu_auditoria,
        "9": demostrar_pila,
    }
    opcion = ""
    while opcion != "0":
        mostrar_menu()
        opcion = input("Opcion: ").strip()
        accion = acciones.get(opcion)
        if accion is not None:
            try:
                accion(simulador)
            except (ValueError, IndexError, EstructuraLlenaError, EstructuraVaciaError) as error:
                print(f"Error: {error}")
        elif opcion != "0":
            print("Opcion invalida")


if __name__ == "__main__":
    principal()