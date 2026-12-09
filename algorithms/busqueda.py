import os

from models.registro_log import RegistroLog

def contar_registros(ruta):
    return os.path.getsize(ruta) // RegistroLog.LONGITUD_LINEA

def buscar_en_archivo(ruta, marca_tiempo_busqueda):
    indice_inferior = 0
    indice_superior = contar_registros(ruta) - 1
    with open(ruta, "rb") as archivo:
        while indice_inferior <= indice_superior:
            indice_medio = (indice_inferior + indice_superior) // 2
            archivo.seek(indice_medio * RegistroLog.LONGITUD_LINEA)
            linea = archivo.read(RegistroLog.LONGITUD_LINEA).decode("ascii")
            registro = RegistroLog.desde_linea(linea)
            if registro.marca_tiempo == marca_tiempo_busqueda:
                return registro
            if registro.marca_tiempo < marca_tiempo_busqueda:
                indice_inferior = indice_medio + 1
            else: 
                indice_superior = indice_medio - 1
    return None