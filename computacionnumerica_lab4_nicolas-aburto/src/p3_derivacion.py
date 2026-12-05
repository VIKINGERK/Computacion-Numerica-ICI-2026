from utilidades import leer_lluvia, leer_caudal, guardar_tabla_csv

SUPERFICIE_TALCA_M2 = 232.0e6


def derivada_tres_puntos_central(valor_siguiente, valor_anterior, paso):
    return (valor_siguiente - valor_anterior) / (2 * paso)


def principal():
    lluvia_acumulada_por_hora = leer_lluvia()
    caudal_por_dia = leer_caudal()

    # Inciso 1
    paso_horas = 3.0
    lista_tiempos_horas = [6, 18, 30, 54, 78]
    intensidad_por_tiempo = {}
    for tiempo in lista_tiempos_horas:
        intensidad_por_tiempo[tiempo] = derivada_tres_puntos_central(
            lluvia_acumulada_por_hora[tiempo + paso_horas], lluvia_acumulada_por_hora[tiempo - paso_horas], paso_horas)
        print(f"intensidad_t{tiempo}_mm_h: {intensidad_por_tiempo[tiempo]:.4f}")
    guardar_tabla_csv("p3_intensidad_lluvia.csv", ["t [h]", "P'(t) [mm/h]"],
                           [[t, f"{intensidad_por_tiempo[t]:.4f}"] for t in lista_tiempos_horas])
    tiempo_maxima_intensidad_horas = max(intensidad_por_tiempo, key=intensidad_por_tiempo.get)
    maxima_intensidad_mm_h = intensidad_por_tiempo[tiempo_maxima_intensidad_horas]
    print(f"tiempo_maxima_intensidad_h: {tiempo_maxima_intensidad_horas}")

    # Inciso 2
    intensidad_paso_1_hora_mm_h = derivada_tres_puntos_central(lluvia_acumulada_por_hora[79.0], lluvia_acumulada_por_hora[77.0], 1.0)
    intensidad_paso_3_horas_mm_h = intensidad_por_tiempo[78]
    print(f"intensidad_t78_paso_1h_mm_h: {intensidad_paso_1_hora_mm_h:.4f}")
    print(f"intensidad_t78_paso_3h_mm_h: {intensidad_paso_3_horas_mm_h:.4f}")
    print(f"diferencia_pasos_mm_h: {intensidad_paso_3_horas_mm_h - intensidad_paso_1_hora_mm_h:.4f}")

    # Inciso 3
    volumen_por_hora_m3_h = maxima_intensidad_mm_h / 1000.0 * SUPERFICIE_TALCA_M2
    print(f"volumen_por_hora_talca_m3_h: {volumen_por_hora_m3_h:.4f}")

    # Inciso 4
    lista_dias = [1, 2, 3, 4, 5, 6, 7]
    derivada_caudal_por_dia = {}
    for dia in lista_dias:
        derivada_caudal_por_dia[dia] = derivada_tres_puntos_central(caudal_por_dia[dia + 1], caudal_por_dia[dia - 1], 1.0)
        print(f"derivada_caudal_dia{dia}_m3_s_por_dia: {derivada_caudal_por_dia[dia]:.4f}")
    guardar_tabla_csv("p3_derivada_caudal.csv", ["t [dias]", "Q'(t) [(m3/s)/dia]"],
                           [[d, f"{derivada_caudal_por_dia[d]:.4f}"] for d in lista_dias])
    print(f"dia_subida_mas_rapida: {max(derivada_caudal_por_dia, key=derivada_caudal_por_dia.get)}")
    print(f"dia_bajada_mas_rapida: {min(derivada_caudal_por_dia, key=derivada_caudal_por_dia.get)}")
    for dia in lista_dias[:-1]:
        if derivada_caudal_por_dia[dia] > 0 and derivada_caudal_por_dia[dia + 1] < 0:
            print(f"cambio_de_signo_entre_dias: {dia} y {dia + 1}")


if __name__ == "__main__":
    principal()
