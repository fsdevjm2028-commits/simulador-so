from models.registro_log import RegistroLog
from algorithms.ordenamiento import ordenar_por_mezcla

def registro_a_bytes(registro):
    return registro.a_linea().encode("ascii", errors="replace")

def agregar_registro(ruta, registro):
    with open(ruta, "ab") as archivo:
        archivo.write(registro_a_bytes(registro))

def leer_registros(ruta):
    registros = []
    with open(ruta, "rb") as archivo:
        for linea in archivo:
            registros.append(RegistroLog.desde_linea(linea.decode("ascii")))
    return registros

def escribir_registros(ruta, registros):
    with open(ruta, "wb") as archivo:
        for registro in registros:
            archivo.write(registro_a_bytes(registro))

def ordenar_archivo(ruta):
    registros = leer_registros(ruta)
    registros_ordenados = ordenar_por_mezcla(registros, lambda registro: registro.marca_tiempo)
    escribir_registros(ruta, registros_ordenados)