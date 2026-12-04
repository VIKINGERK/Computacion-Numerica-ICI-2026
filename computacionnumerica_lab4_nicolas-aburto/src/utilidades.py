import csv
import os

RUTA_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA_RESULTADOS = os.path.join(RUTA_BASE, "results")


def leer_lluvia():
    lluvia_acumulada_por_hora = {}
    ruta_archivo = os.path.join(RUTA_BASE, "data", "lluvia_talca.csv")
    with open(ruta_archivo, newline="", encoding="utf-8") as archivo:
        for fila in csv.DictReader(archivo):
            if fila["lluvia_acumulada_mm"] != "":
                lluvia_acumulada_por_hora[float(fila["tiempo_horas"])] = float(fila["lluvia_acumulada_mm"])
    return lluvia_acumulada_por_hora


def leer_caudal():
    caudal_por_dia = {}
    ruta_archivo = os.path.join(RUTA_BASE, "data", "caudal_maule.csv")
    with open(ruta_archivo, newline="", encoding="utf-8") as archivo:
        for fila in csv.DictReader(archivo):
            caudal_por_dia[int(fila["tiempo_dias"])] = float(fila["caudal_m3_s"])
    return caudal_por_dia


def guardar_tabla_csv(nombre_archivo, lista_encabezados, lista_filas):
    os.makedirs(RUTA_RESULTADOS, exist_ok=True)
    ruta_archivo = os.path.join(RUTA_RESULTADOS, nombre_archivo)
    with open(ruta_archivo, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(lista_encabezados)
        for fila in lista_filas:
            escritor.writerow(fila)
