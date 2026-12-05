from utilidades import leer_lluvia
from p1_newton import construir_tabla_diferencias_divididas, evaluar_newton_regresivo

SUPERFICIE_TALCA_M2 = 232.0e6
VOLUMEN_PISCINA_OLIMPICA_M3 = 2500.0


def principal():
    lluvia_acumulada_por_hora = leer_lluvia()

    # Inciso 1
    lluvia_total_mm = lluvia_acumulada_por_hora[96.0]
    volumen_total_m3 = lluvia_total_mm / 1000.0 * SUPERFICIE_TALCA_M2
    print(f"volumen_total_talca_m3: {volumen_total_m3:.4f}")
    print(f"cantidad_piscinas_olimpicas: {volumen_total_m3 / VOLUMEN_PISCINA_OLIMPICA_M3:.4f}")

    # Inciso 2
    lista_nodos_horas = [39.0, 42.0, 45.0, 51.0, 54.0]
    lista_lluvia_nodos_mm = [lluvia_acumulada_por_hora[nodo] for nodo in lista_nodos_horas]
    tabla_diferencias = construir_tabla_diferencias_divididas(lista_nodos_horas, lista_lluvia_nodos_mm)
    lluvia_estimada_48_mm = evaluar_newton_regresivo(lista_nodos_horas, tabla_diferencias, 48.0)
    lluvia_real_48_mm = 82.4
    lluvia_acumulada_24_mm = lluvia_acumulada_por_hora[24.0]
    lluvia_acumulada_72_mm = lluvia_acumulada_por_hora[72.0]

    lluvia_dia_23_estimada_mm = lluvia_estimada_48_mm - lluvia_acumulada_24_mm
    lluvia_dia_24_estimada_mm = lluvia_acumulada_72_mm - lluvia_estimada_48_mm
    lluvia_dia_23_real_mm = lluvia_real_48_mm - lluvia_acumulada_24_mm
    lluvia_dia_24_real_mm = lluvia_acumulada_72_mm - lluvia_real_48_mm
    print(f"lluvia_dia_23_estimada_mm: {lluvia_dia_23_estimada_mm:.4f}")
    print(f"lluvia_dia_24_estimada_mm: {lluvia_dia_24_estimada_mm:.4f}")
    print(f"lluvia_dia_23_real_mm: {lluvia_dia_23_real_mm:.4f}")
    print(f"lluvia_dia_24_real_mm: {lluvia_dia_24_real_mm:.4f}")
    print(f"cambio_dia_23_mm: {lluvia_dia_23_real_mm - lluvia_dia_23_estimada_mm:.4f}")
    print(f"cambio_dia_24_mm: {lluvia_dia_24_real_mm - lluvia_dia_24_estimada_mm:.4f}")


if __name__ == "__main__":
    principal()
