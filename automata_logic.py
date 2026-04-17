# Lógica basada en el Reporte Técnico 

def generar_cadenas(alfabeto, max_len):
    """Genera cadenas sobre Σ hasta longitud n """
    resultado = [""]
    for i in range(1, max_len + 1):
        nuevas = []
        for cadena in resultado:
            for simbolo in alfabeto:
                nuevas.append(cadena + simbolo)
        resultado.extend(nuevas)
    
    # Eliminar duplicados manteniendo orden 
    final = []
    [final.append(x) for x in resultado if x not in final]
    return final

def union_lenguajes(L1, L2):
    """Unir dos lenguajes sin repetir elementos """
    resultado = list(L1)
    for elemento in L2:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado

def concatenacion(L1, L2):
    """Construir combinaciones entre dos lenguajes """
    return [str(x) + str(y) for x in L1 for y in L2]

def kleene_star(L, max_iter):
    """Construir L* (cero o más repeticiones) """
    resultado = [""]
    actual = [""]
    for i in range(1, max_iter + 1):
        nuevo = []
        for x in actual:
            for y in L:
                cadena = str(x) + str(y)
                nuevo.append(cadena)
        
        for elemento in nuevo:
            if elemento not in resultado:
                resultado.append(elemento)
        actual = nuevo
    return resultado

def pertenece(cadena, lenguaje):
    """Verifica si una cadena pertenece al lenguaje"""
    return cadena in lenguaje