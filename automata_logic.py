# I. Generar todas las cadenas hasta longitud n 
def generar_cadenas(alfabeto, max_len):
    resultado = [""]
    for i in range(1, max_len + 1):
        nuevas = []
        for cadena in resultado:
            for simbolo in alfabeto:
                # Concatenación de cadena + símbolo
                nuevas.append(cadena + simbolo)
        resultado.extend(nuevas)
    
    # Eliminar duplicados
    final = []
    for elemento in resultado:
        if elemento not in final:
            final.append(elemento)
    return final

# II. Pertenencia 
def pertenece(cadena, lenguaje):
    for elemento in lenguaje:
        if elemento == cadena:
            return True
    return False

# III. Unión de lenguajes 
def union(L1, L2):
    resultado = list(L1) # Copia de L1 
    for elemento in L2:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado

# IV. Concatenación de lenguajes 
def concatenacion(L1, L2):
    resultado = []
    for x in L1:
        for y in L2:
            resultado.append(str(x) + str(y)) # x + y 
    return resultado

# V. Clausura de Kleene (L*) 
def kleene(L, max_iter):
    resultado = [""] # lista con "" 
    actual = [""]    # actual con "" 
    for i in range(1, max_iter + 1):
        nuevo = []
        for x in actual:
            for y in L:
                cadena = str(x) + str(y)
                nuevo.append(cadena)
        
        # Agregar a resultado sin repetir 
        for elemento in nuevo:
            if elemento not in resultado:
                resultado.append(elemento)
        actual = nuevo # actual <- nuevo 
    return resultado

# VI. Kleene Plus (L+) 
def kleene_plus(L, max_iter):
    ks = kleene(L, max_iter)
    resultado = []
    for elemento in ks:
        if elemento != "": # SI elemento diferente de cadena vacía 
            resultado.append(elemento)
    return resultado

# VII. Analizar Crecimiento 
def analizar_crecimiento(L):
    analisis = []
    for i in range(1, 6): # DESDE 1 HASTA 5 
        res = kleene(L, i)
        analisis.append({
            "iteracion": i,
            "cantidad": len(res) # tamaño(resultado) 
        })
    return analisis