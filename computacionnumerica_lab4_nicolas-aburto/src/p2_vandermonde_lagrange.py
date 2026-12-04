import math
from utilidades import leer_caudal, guardar_tabla_markdown


def resolver_sistema_gauss(matriz_coeficientes, vector_terminos):
    cantidad_incognitas = len(vector_terminos)
    matriz_aumentada = []
    for fila in range(cantidad_incognitas):
        matriz_aumentada.append(list(matriz_coeficientes[fila]) + [vector_terminos[fila]])
    for columna in range(cantidad_incognitas):
        fila_pivote = columna
        for fila in range(columna + 1, cantidad_incognitas):
            if abs(matriz_aumentada[fila][columna]) > abs(matriz_aumentada[fila_pivote][columna]):
                fila_pivote = fila
        matriz_aumentada[columna], matriz_aumentada[fila_pivote] = matriz_aumentada[fila_pivote], matriz_aumentada[columna]
        for fila in range(columna + 1, cantidad_incognitas):
            factor_eliminacion = matriz_aumentada[fila][columna] / matriz_aumentada[columna][columna]
            for posicion in range(columna, cantidad_incognitas + 1):
                matriz_aumentada[fila][posicion] -= factor_eliminacion * matriz_aumentada[columna][posicion]
    solucion = [0.0] * cantidad_incognitas
    for fila in range(cantidad_incognitas - 1, -1, -1):
        suma_conocida = 0.0
        for posicion in range(fila + 1, cantidad_incognitas):
            suma_conocida += matriz_aumentada[fila][posicion] * solucion[posicion]
        solucion[fila] = (matriz_aumentada[fila][cantidad_incognitas] - suma_conocida) / matriz_aumentada[fila][fila]
    return solucion


def construir_vandermonde(lista_nodos):
    grado_polinomio = len(lista_nodos) - 1
    matriz_vandermonde = []
    for nodo in lista_nodos:
        matriz_vandermonde.append([nodo ** potencia for potencia in range(grado_polinomio, -1, -1)])
    return matriz_vandermonde


def evaluar_polinomio(lista_coeficientes, punto_evaluado):
    resultado_polinomio = 0.0
    for coeficiente in lista_coeficientes:
        resultado_polinomio = resultado_polinomio * punto_evaluado + coeficiente
    return resultado_polinomio


def evaluar_lagrange(lista_nodos, lista_valores, punto_evaluado):
    resultado_polinomio = 0.0
    for indice_base in range(len(lista_nodos)):
        valor_base_lagrange = 1.0
        for indice_otro in range(len(lista_nodos)):
            if indice_otro != indice_base:
                valor_base_lagrange *= (punto_evaluado - lista_nodos[indice_otro]) / (lista_nodos[indice_base] - lista_nodos[indice_otro])
        resultado_polinomio += lista_valores[indice_base] * valor_base_lagrange
    return resultado_polinomio


def convertir_a_fecha_hora(tiempo_dias):
    dia_entero = int(math.floor(tiempo_dias))
    horas_decimales = (tiempo_dias - dia_entero) * 24
    hora_entera = int(horas_decimales)
    minutos_enteros = int(round((horas_decimales - hora_entera) * 60))
    return f"{22 + dia_entero} jun {hora_entera:02d}:{minutos_enteros:02d} GMT"


def principal():
    caudal_por_dia = leer_caudal()

    # Inciso 1
    lista_nodos_cubico = [0, 1, 2, 3]
    lista_caudal_cubico = [caudal_por_dia[nodo] for nodo in lista_nodos_cubico]
    matriz_vandermonde = construir_vandermonde(lista_nodos_cubico)
    coeficientes_cubico = resolver_sistema_gauss(matriz_vandermonde, lista_caudal_cubico)
    nombres_coeficientes = ["a3", "a2", "a1", "a0"]
    for indice in range(4):
        print(f"coeficiente_{nombres_coeficientes[indice]}: {coeficientes_cubico[indice]:.4f}")
    guardar_tabla_markdown("p2_vandermonde.md", ["t^3", "t^2", "t", "1", "Q [m3/s]"],
                           [matriz_vandermonde[i] + [lista_caudal_cubico[i]] for i in range(4)])

    # Inciso 2
    instante_verificacion_dias = 2.5
    caudal_vandermonde = evaluar_polinomio(coeficientes_cubico, instante_verificacion_dias)
    caudal_lagrange = evaluar_lagrange(lista_nodos_cubico, lista_caudal_cubico, instante_verificacion_dias)
    print(f"caudal_vandermonde_t2_5_m3_s: {caudal_vandermonde:.4f}")
    print(f"caudal_lagrange_t2_5_m3_s: {caudal_lagrange:.4f}")

    # Inciso 3
    coeficiente_a3, coeficiente_a2, coeficiente_a1, coeficiente_a0 = coeficientes_cubico
    coeficiente_derivada_cuadratico = 3 * coeficiente_a3
    coeficiente_derivada_lineal = 2 * coeficiente_a2
    coeficiente_derivada_constante = coeficiente_a1
    discriminante = coeficiente_derivada_lineal ** 2 - 4 * coeficiente_derivada_cuadratico * coeficiente_derivada_constante
    raiz_con_suma = (-coeficiente_derivada_lineal + math.sqrt(discriminante)) / (2 * coeficiente_derivada_cuadratico)
    raiz_con_resta = (-coeficiente_derivada_lineal - math.sqrt(discriminante)) / (2 * coeficiente_derivada_cuadratico)
    print(f"discriminante: {discriminante:.4f}")
    print(f"raiz_con_suma_dias: {raiz_con_suma:.4f}")
    print(f"raiz_con_resta_dias: {raiz_con_resta:.4f}")
    for raiz in [raiz_con_suma, raiz_con_resta]:
        segunda_derivada = 6 * coeficiente_a3 * raiz + 2 * coeficiente_a2
        print(f"segunda_derivada_en_{raiz:.4f}: {segunda_derivada:.4f}")
        if segunda_derivada < 0 and min(lista_nodos_cubico) <= raiz <= max(lista_nodos_cubico):
            instante_peak_cubico = raiz
    caudal_peak_cubico = evaluar_polinomio(coeficientes_cubico, instante_peak_cubico)
    print(f"instante_peak_cubico_dias: {instante_peak_cubico:.4f}")
    print(f"caudal_peak_cubico_m3_s: {caudal_peak_cubico:.4f}")
    print(f"fecha_hora_peak_cubico: {convertir_a_fecha_hora(instante_peak_cubico)}")

    # Inciso 4
    lista_nodos_cuadratico = [1, 2, 3]
    lista_caudal_cuadratico = [caudal_por_dia[nodo] for nodo in lista_nodos_cuadratico]
    coeficientes_cuadratico = resolver_sistema_gauss(construir_vandermonde(lista_nodos_cuadratico), lista_caudal_cuadratico)
    coeficiente_b2, coeficiente_b1, coeficiente_b0 = coeficientes_cuadratico
    instante_peak_cuadratico = -coeficiente_b1 / (2 * coeficiente_b2)
    caudal_peak_cuadratico = evaluar_polinomio(coeficientes_cuadratico, instante_peak_cuadratico)
    for indice, nombre in enumerate(["b2", "b1", "b0"]):
        print(f"coeficiente_{nombre}: {coeficientes_cuadratico[indice]:.4f}")
    print(f"instante_peak_cuadratico_dias: {instante_peak_cuadratico:.4f}")
    print(f"caudal_peak_cuadratico_m3_s: {caudal_peak_cuadratico:.4f}")
    print(f"fecha_hora_peak_cuadratico: {convertir_a_fecha_hora(instante_peak_cuadratico)}")
    if min(lista_nodos_cubico) <= instante_peak_cubico <= max(lista_nodos_cubico):
        print("peak_cubico: interpolacion")
    else:
        print("peak_cubico: extrapolacion")
    if min(lista_nodos_cuadratico) <= instante_peak_cuadratico <= max(lista_nodos_cuadratico):
        print("peak_cuadratico: interpolacion")
    else:
        print("peak_cuadratico: extrapolacion")
    print(f"diferencia_instantes_dias: {instante_peak_cuadratico - instante_peak_cubico:.4f}")
    print(f"diferencia_caudales_m3_s: {caudal_peak_cuadratico - caudal_peak_cubico:.4f}")


if __name__ == "__main__":
    principal()
