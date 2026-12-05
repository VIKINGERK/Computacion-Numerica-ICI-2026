import numpy
from utilidades import leer_caudal, guardar_tabla_csv

SEGUNDOS_POR_DIA = 86400.0


def regla_trapecio_compuesta(lista_valores, paso):
    suma_interiores = sum(lista_valores[1:-1])
    return paso / 2 * (lista_valores[0] + 2 * suma_interiores + lista_valores[-1])


def regla_simpson_por_bloques(lista_valores, paso):
    volumen_total = 0.0
    for inicio in range(0, len(lista_valores) - 1, 2):
        volumen_total += paso / 3 * (lista_valores[inicio] + 4 * lista_valores[inicio + 1] + lista_valores[inicio + 2])
    return volumen_total


def regla_simpson_tres_octavos_por_bloques(lista_valores, paso):
    volumen_total = 0.0
    for inicio in range(0, len(lista_valores) - 1, 3):
        volumen_total += 3 * paso / 8 * (lista_valores[inicio] + 3 * lista_valores[inicio + 1]
                                         + 3 * lista_valores[inicio + 2] + lista_valores[inicio + 3])
    return volumen_total


def regla_newton_cotes_cuatro_por_bloques(lista_valores, paso):
    volumen_total = 0.0
    for inicio in range(0, len(lista_valores) - 1, 4):
        volumen_total += 2 * paso / 45 * (7 * lista_valores[inicio] + 32 * lista_valores[inicio + 1]
                                          + 12 * lista_valores[inicio + 2] + 32 * lista_valores[inicio + 3]
                                          + 7 * lista_valores[inicio + 4])
    return volumen_total


def principal():
    caudal_por_dia = leer_caudal()
    lista_caudales_m3_s = [caudal_por_dia[dia] for dia in range(0, 13)]

    volumen_trapecio_m3 = regla_trapecio_compuesta(lista_caudales_m3_s, SEGUNDOS_POR_DIA)
    volumen_simpson_m3 = regla_simpson_por_bloques(lista_caudales_m3_s, SEGUNDOS_POR_DIA)
    volumen_simpson_tres_octavos_m3 = regla_simpson_tres_octavos_por_bloques(lista_caudales_m3_s, SEGUNDOS_POR_DIA)
    volumen_newton_cotes_cuatro_m3 = regla_newton_cotes_cuatro_por_bloques(lista_caudales_m3_s, SEGUNDOS_POR_DIA)

    print(f"volumen_trapecio_Mm3: {volumen_trapecio_m3 / 1e6:.4f}")
    print(f"volumen_simpson_Mm3: {volumen_simpson_m3 / 1e6:.4f}")
    print(f"volumen_simpson_tres_octavos_Mm3: {volumen_simpson_tres_octavos_m3 / 1e6:.4f}")
    print(f"volumen_newton_cotes_cuatro_Mm3: {volumen_newton_cotes_cuatro_m3 / 1e6:.4f}")

    funcion_trapecio_numpy = getattr(numpy, "trapezoid", None) or numpy.trapz
    verificacion_trapecio_numpy_m3 = funcion_trapecio_numpy(lista_caudales_m3_s, dx=SEGUNDOS_POR_DIA)
    print(f"verificacion_numpy_trapecio_Mm3: {verificacion_trapecio_numpy_m3 / 1e6:.4f}")

    # Inciso 5
    caudal_base_m3_s = 268.15
    volumen_base_m3 = caudal_base_m3_s * 12 * SEGUNDOS_POR_DIA
    exceso_m3 = volumen_simpson_m3 - volumen_base_m3
    capacidad_colbun_m3 = 1544.0e6
    print(f"volumen_base_sin_temporal_Mm3: {volumen_base_m3 / 1e6:.4f}")
    print(f"exceso_Mm3: {exceso_m3 / 1e6:.4f}")
    print(f"exceso_porcentaje_colbun: {exceso_m3 / capacidad_colbun_m3 * 100:.4f}")

    guardar_tabla_csv("p4_volumenes.csv", ["Regla", "Bloques", "V [Mm3]"], [
        ["Trapecio", "12 x 1 tramo", f"{volumen_trapecio_m3 / 1e6:.4f}"],
        ["Simpson 1/3", "6 x 2 tramos", f"{volumen_simpson_m3 / 1e6:.4f}"],
        ["Simpson 3/8", "4 x 3 tramos", f"{volumen_simpson_tres_octavos_m3 / 1e6:.4f}"],
        ["Newton-Cotes n=4", "3 x 4 tramos", f"{volumen_newton_cotes_cuatro_m3 / 1e6:.4f}"]])


if __name__ == "__main__":
    principal()
