def ordenar_por_mezcla(elementos, obtener_clave):
    if len(elementos) <= 1:
        return list(elementos)
    punto_medio = len(elementos) // 2
    mitad_izquierda = ordenar_por_mezcla(elementos[:punto_medio], obtener_clave)
    mitad_derecha = ordenar_por_mezcla(elementos[punto_medio:], obtener_clave)
    return mezclar(mitad_izquierda,mitad_derecha, obtener_clave)

def mezclar(mitad_izquierda, mitad_derecha, obtener_clave):
    resultado = []
    indice_izquierdo = 0
    indice_derecho = 0
    while indice_izquierdo < len(mitad_izquierda) and indice_derecho < len(mitad_derecha):
        if obtener_clave(mitad_izquierda[indice_izquierdo]) <= obtener_clave(mitad_derecha[indice_derecho]):
            resultado.append(mitad_izquierda[indice_izquierdo])
            indice_izquierdo += 1
        else:
            resultado.append(mitad_derecha[indice_derecho])
            indice_derecho += 1
    resultado.extend(mitad_izquierda[indice_izquierdo:])
    resultado.extend(mitad_derecha[indice_derecho:])
    return resultado