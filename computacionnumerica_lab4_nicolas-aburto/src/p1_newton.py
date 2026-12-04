import numpy
from utilidades import leer_lluvia, guardar_tabla_markdown


def construir_tabla_diferencias_divididas(lista_nodos, lista_valores):
    cantidad_nodos = len(lista_nodos)
    tabla_diferencias = [list(lista_valores)]
    for orden in range(1, cantidad_nodos):
        columna_anterior = tabla_diferencias[orden - 1]
        columna_nueva = []
        for indice in range(cantidad_nodos - orden):
            numerador = columna_anterior[indice + 1] - columna_anterior[indice]
            denominador = lista_nodos[indice + orden] - lista_nodos[indice]
            columna_nueva.append(numerador / denominador)
        tabla_diferencias.append(columna_nueva)
    return tabla_diferencias


def evaluar_newton_progresivo(lista_nodos, tabla_diferencias, punto_evaluado):
    resultado_polinomio = tabla_diferencias[0][0]
    producto_acumulado = 1.0
    for orden in range(1, len(lista_nodos)):
        producto_acumulado = producto_acumulado * (punto_evaluado - lista_nodos[orden - 1])
        resultado_polinomio = resultado_polinomio + tabla_diferencias[orden][0] * producto_acumulado
    return resultado_polinomio


def evaluar_newton_regresivo(lista_nodos, tabla_diferencias, punto_evaluado):
    indice_ultimo_nodo = len(lista_nodos) - 1
    resultado_polinomio = tabla_diferencias[0][indice_ultimo_nodo]
    producto_acumulado = 1.0
    for orden in range(1, len(lista_nodos)):
        producto_acumulado = producto_acumulado * (punto_evaluado - lista_nodos[indice_ultimo_nodo - orden + 1])
        resultado_polinomio = resultado_polinomio + tabla_diferencias[orden][indice_ultimo_nodo - orden] * producto_acumulado
    return resultado_polinomio


def principal():
    lluvia_acumulada_por_hora = leer_lluvia()
    lista_nodos_horas = [39.0, 42.0, 45.0, 51.0, 54.0]
    lista_lluvia_nodos_mm = [lluvia_acumulada_por_hora[nodo] for nodo in lista_nodos_horas]
    tiempo_dato_perdido_horas = 48.0

    # Inciso 1
    tabla_diferencias = construir_tabla_diferencias_divididas(lista_nodos_horas, lista_lluvia_nodos_mm)
    for orden in range(len(tabla_diferencias)):
        for indice in range(len(tabla_diferencias[orden])):
            print(f"diferencia_dividida_orden_{orden}_indice_{indice}: {tabla_diferencias[orden][indice]:.4f}")
    filas_tabla = []
    for indice in range(len(lista_nodos_horas)):
        fila = [lista_nodos_horas[indice]]
        for orden in range(len(tabla_diferencias)):
            if indice < len(tabla_diferencias[orden]):
                fila.append(f"{tabla_diferencias[orden][indice]:.4f}")
            else:
                fila.append("")
        filas_tabla.append(fila)
    guardar_tabla_markdown("p1_diferencias_divididas.md",
                           ["t [h]", "f[xi]", "orden 1", "orden 2", "orden 3", "orden 4"], filas_tabla)

    # Inciso 2
    distancia_al_primer_nodo_horas = tiempo_dato_perdido_horas - lista_nodos_horas[0]
    distancia_al_ultimo_nodo_horas = lista_nodos_horas[-1] - tiempo_dato_perdido_horas
    print(f"distancia_al_primer_nodo_horas: {distancia_al_primer_nodo_horas:.4f}")
    print(f"distancia_al_ultimo_nodo_horas: {distancia_al_ultimo_nodo_horas:.4f}")
    if distancia_al_ultimo_nodo_horas < distancia_al_primer_nodo_horas:
        print("formula_elegida: regresiva")
    else:
        print("formula_elegida: progresiva")
    lluvia_estimada_regresiva_mm = evaluar_newton_regresivo(lista_nodos_horas, tabla_diferencias, tiempo_dato_perdido_horas)
    lluvia_estimada_progresiva_mm = evaluar_newton_progresivo(lista_nodos_horas, tabla_diferencias, tiempo_dato_perdido_horas)
    print(f"lluvia_estimada_regresiva_mm: {lluvia_estimada_regresiva_mm:.4f}")
    print(f"lluvia_estimada_progresiva_mm: {lluvia_estimada_progresiva_mm:.4f}")
    coeficientes_numpy = numpy.polyfit(lista_nodos_horas, lista_lluvia_nodos_mm, 4)
    print(f"verificacion_numpy_lluvia_mm: {numpy.polyval(coeficientes_numpy, tiempo_dato_perdido_horas):.4f}")

    # Inciso 3
    lista_nodos_con_quinto = lista_nodos_horas + [57.0]
    lista_lluvia_con_quinto = lista_lluvia_nodos_mm + [lluvia_acumulada_por_hora[57.0]]
    tabla_con_quinto = construir_tabla_diferencias_divididas(lista_nodos_con_quinto, lista_lluvia_con_quinto)
    diferencia_dividida_orden_5 = tabla_con_quinto[5][0]
    producto_factores = 1.0
    for nodo in lista_nodos_horas:
        producto_factores = producto_factores * (tiempo_dato_perdido_horas - nodo)
    error_estimado_mm = diferencia_dividida_orden_5 * producto_factores
    print(f"diferencia_dividida_orden_5: {diferencia_dividida_orden_5:.6f}")
    print(f"producto_factores: {producto_factores:.4f}")
    print(f"error_estimado_mm: {error_estimado_mm:.4f}")

    # Inciso 4
    lluvia_real_respaldo_mm = 82.4
    error_real_mm = lluvia_real_respaldo_mm - lluvia_estimada_regresiva_mm
    error_absoluto_mm = abs(error_real_mm)
    error_relativo_porcentaje = error_absoluto_mm / lluvia_real_respaldo_mm * 100
    print(f"error_real_con_signo_mm: {error_real_mm:.4f}")
    print(f"error_absoluto_mm: {error_absoluto_mm:.4f}")
    print(f"error_relativo_porcentaje: {error_relativo_porcentaje:.4f}")


if __name__ == "__main__":
    principal()
