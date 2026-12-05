# Laboratorio 4 — Computación Numérica

Nicolás Aburto & Francisco Cartes

## Descripción
Interpolación (Newton, Vandermonde, Lagrange), diferenciación e integración numérica aplicadas al sistema frontal de junio 2023 en el Maule.
Datos: lluvia acumulada en Talca (ERA5, `data/lluvia_talca.csv`) y caudal medio diario del río Maule (GloFAS, `data/caudal_maule.csv`).

## Estructura
```
data/       lluvia_talca.csv, caudal_maule.csv
src/        p1..p5 (un script por pregunta) + utilidades.py (lectura de CSV y tablas)
results/    tablas generadas en Markdown
informe.md  respuestas
```

## Cómo ejecutar
Python 3.12. Desde la raíz del repositorio:
```
python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py
```
(`p5` reutiliza funciones de `p1`.) NumPy solo se usa para verificar.

## Herramientas de IA
- Claude (Anthropic): correccion de scripts e informe.
