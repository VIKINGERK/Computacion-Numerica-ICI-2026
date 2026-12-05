# Informe — Laboratorio 4

Nicolás Aburto & Francisco Cartes 

Unidades: mm, h, m³/s, m³, Mm³ · 4 decimales.

---

## Pregunta 1 — Recuperar el dato perdido (Interpolación de Newton)

### 1.1
**Pregunta:** Con los 5 nodos S = {39, 42, 45, 51, 54} de la Tabla 1, construya la tabla de diferencias divididas hasta orden 4. Observe que los nodos no son equiespaciados.

**Respuesta:**

| t [h] | f[xi] [mm] | orden 1 | orden 2 | orden 3 | orden 4 |
|---|---|---|---|---|---|
| 39 | 74,4000 | 0,9000 | −0,0778 | 0,0213 | −0,0024 |
| 42 | 77,1000 | 0,4333 | 0,1778 | −0,0145 | |
| 45 | 78,4000 | 2,0333 | 0,0037 | | |
| 51 | 90,6000 | 2,0667 | | | |
| 54 | 96,8000 | | | | |

*(Tabla de `results/p1_diferencias_divididas.csv`; p1: `diferencia_dividida_orden_0_indice_0` … `diferencia_dividida_orden_4_indice_0`)*

Ejemplo de cálculo:

f[x₀, x₁] = (77,1 − 74,4) / (42 − 39) = 0,9000 mm/h

Los nodos no son equiespaciados porque entre 45 y 51 hay un salto de 6 h (debido al dato perdido en t = 48 h), mientras que el resto de los tramos tienen paso de 3 h.

---

### 1.2
**Pregunta:** Decida si t = 48 está más cerca de x₀ o de x₄, escriba N(t) con la fórmula de Newton que corresponda y estime P(48). ¿Cambiaría el resultado si usara la otra fórmula? Justifique.

**Respuesta:**
Como |48 − 39| = 9 h y |54 − 48| = 6 h, el punto t = 48 h está más cerca de x₄ = 54 h, por lo que se emplea la fórmula **regresiva** (p1: `distancia_al_primer_nodo_horas`, `distancia_al_ultimo_nodo_horas`, `formula_elegida`):

N(t) = f[x₄] + f[x₃, x₄]·(t − x₄) + f[x₂, x₃, x₄]·(t − x₄)(t − x₃) + f[x₁, …, x₄]·(t − x₄)(t − x₃)(t − x₂) + f[x₀, …, x₄]·(t − x₄)(t − x₃)(t − x₂)(t − x₁)

Reemplazando en t = 48 h:

N(48) = 96,8 + 2,0667·(−6) + 0,0037·(−6)(−3) − 0,0145·(−6)(−3)(3) − 0,0024·(−6)(−3)(3)(6)

**P(48) ≈ 82,9100 mm** (p1: `lluvia_estimada_regresiva_mm`)

*(Los coeficientes se muestran redondeados a 4 decimales; el cálculo interno conserva toda la precisión flotante).*

**¿Cambiaría con la fórmula progresiva?** No. Ambas entregan exactamente **82,9100 mm** (p1: `lluvia_estimada_regresiva_mm`, `lluvia_estimada_progresiva_mm`; verificación NumPy: `verificacion_numpy_lluvia_mm`), ya que el polinomio interpolador de grado ≤ 4 que pasa por los 5 nodos es único; solo cambia el orden algebraico en que se agrupan los factores y el eventual redondeo intermedio.

---

### 1.3
**Pregunta:** Agregue el nodo t = 57 y use el término f[x₀, …, x₅](t − x₀)⋯(t − x₄) para estimar el error cometido en P(48).

**Respuesta:**
Incorporando t = 57 h (P(57) = 102,2 mm), la diferencia dividida de orden 5 es f[x₀, …, x₅] = 0,000171 mm/h⁵ (p1: `diferencia_dividida_orden_5`).

Error estimado(48) ≈ f[x₀, …, x₅]·(48 − 39)(48 − 42)(48 − 45)(48 − 51)(48 − 54)

Error estimado(48) = 0,000171 · (9)(6)(3)(−3)(−6) = 0,000171 · 2916 = **0,5000 mm** (p1: `producto_factores`, `error_estimado_mm`)

---

### 1.4
**Pregunta:** Más tarde se recuperó el dato desde un respaldo: P(48) = 82,4 mm. Calcule el error absoluto y relativo de su estimación del inciso 2 y compárelo en magnitud y en signo con el error estimado en el inciso 3. ¿Qué hipótesis de la fórmula del error no se cumple del todo con datos de lluvia?

**Respuesta:**
* **Error real con signo:** 82,4 − 82,9100 = **−0,5100 mm** (p1: `error_real_con_signo_mm`)
* **Error absoluto:** |−0,5100| = **0,5100 mm** (p1: `error_absoluto_mm`)
* **Error relativo:** 0,5100 / 82,4 · 100 % = **0,6189 %** (p1: `error_relativo_porcentaje`)

**Comparación:**
* **En magnitud:** el error estimado (0,5000 mm) es prácticamente idéntico al error real (0,5100 mm), por lo que el término de orden 5 captura muy bien el orden de magnitud del error.
* **En signo:** tienen signos opuestos (+0,5000 mm frente a −0,5100 mm); el polinomio sobreestimó la lluvia acumulada real, mientras que el término residual predecía una subestimación.

**Hipótesis que falla:** La fórmula teórica E(t) = [f⁽⁵⁾(ξ) / 5!]·Π(t − xᵢ) requiere que f⁽⁵⁾ exista, sea continua y no cambie de signo en el intervalo. Como la lluvia acumulada crece por pulsos o ráfagas irregulares (pendientes locales entre 0,43 y 2,07 mm/h), sus derivadas de orden superior oscilan y cambian de signo; además, t = 57 h es un nodo externo al tramo central.

---

## Pregunta 2 — ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)

### 2.1
**Pregunta:** Plantee el sistema AX = B de 4 × 4 con la matriz de Vandermonde para P₃(t) = a₃t³ + a₂t² + a₁t + a₀ y resuélvalo.

**Respuesta:**
Con los nodos S = {0, 1, 2, 3}:

| t³ | t² | t | 1 | Q [m³/s] |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1072,99 |
| 1 | 1 | 1 | 1 | 3442,50 |
| 8 | 4 | 2 | 1 | 5481,77 |
| 27 | 9 | 3 | 1 | 5210,95 |

*(Tabla de `results/p2_vandermonde.csv`)*

Resolviendo por eliminación gaussiana:
* a₃ = −329,9750 (m³/s)/día³ (p2: `coeficiente_a3`)
* a₂ = 824,8050 (m³/s)/día² (p2: `coeficiente_a2`)
* a₁ = 1874,6800 (m³/s)/día (p2: `coeficiente_a1`)
* a₀ = 1072,9900 m³/s (p2: `coeficiente_a0`)

P₃(t) = −329,9750·t³ + 824,8050·t² + 1874,6800·t + 1072,9900 [m³/s]

---

### 2.2
**Pregunta:** Escriba el mismo polinomio en la forma de Lagrange y verifique que ambas formas entregan el mismo valor en t = 2,5.

**Respuesta:**

P₃(t) = Σ Qᵢ·Lᵢ(t), con Lᵢ(t) = Π (t − tⱼ) / (tᵢ − tⱼ), para j ≠ i, i = 0, 1, 2, 3

Desarrollado explícitamente:

P₃(t) = 1072,99·(t−1)(t−2)(t−3)/(−6) + 3442,50·t(t−2)(t−3)/2 + 5481,77·t(t−1)(t−3)/(−2) + 5210,95·t(t−1)(t−2)/6

Evaluando en t = 2,5 días:
* **Vandermonde:** P₃(2,5) = **5758,8619 m³/s** (p2: `caudal_vandermonde_t2_5_m3_s`)
* **Lagrange:** P₃(2,5) = **5758,8619 m³/s** (p2: `caudal_lagrange_t2_5_m3_s`)

Ambos métodos coinciden exactamente debido a la unicidad del polinomio interpolador.

---

### 2.3
**Pregunta:** Derive P₃(t), resuelva P₃′(t) = 0 y elija la raíz que tiene sentido físico. Obtenga el instante t\* del peak, el caudal máximo P₃(t\*) y exprese t\* como fecha y hora aproximada.

**Respuesta:**
Derivando el polinomio cúbico:

P₃′(t) = −989,9250·t² + 1649,6100·t + 1874,6800 = 0

Con Δ = b² − 4ac = 10 144 383,5481 (p2: `discriminante`):

t = [−1649,6100 ± √10 144 383,5481] / [2·(−989,9250)]  →  t₁ = −0,7755 días, t₂ = 2,4419 días (p2: `raiz_con_suma_dias`, `raiz_con_resta_dias`)

* **Elección de raíz:** Se elige **t\* = 2,4419 días** porque pertenece al intervalo [0, 3] y cumple P₃″(2,4419) = −3185,0249 < 0 (máximo local; p2: `segunda_derivada_en_2.4419`). La raíz t₁ = −0,7755 queda fuera del periodo analizado y corresponde a un mínimo.
* **Caudal máximo:** P₃(2,4419) = **5764,2986 m³/s** (p2: `caudal_peak_cubico_m3_s`).
* **Fecha y hora:** 2 días + 0,4419 · 24 h = 2 días + 10 h 36 min → **24 de junio, 10:36 GMT** (p2: `instante_peak_cubico_dias`, `fecha_hora_peak_cubico`).

El máximo instantáneo estimado supera el promedio diario más alto (5481,77 m³/s), lo cual es consistente con el suavizado propio de los promedios diarios.

---

### 2.4
**Pregunta:** Repita el inciso 3 con el polinomio de grado 2 por S = {1, 2, 3}. Compare ambos peaks y diga si cada cálculo es interpolación o extrapolación.

**Respuesta:**
Ajustando P₂(t) = b₂t² + b₁t + b₀ en S = {1, 2, 3}:

P₂(t) = −1155,0450·t² + 5504,4050·t − 906,8600 [m³/s] (p2: `coeficiente_b2`, `coeficiente_b1`, `coeficiente_b0`)

Igualando la derivada a cero (P₂′(t) = 2b₂t + b₁ = 0):
* **Instante del peak:** t\* = −5504,4050 / [2·(−1155,0450)] = **2,3828 días** → **24 de junio, 09:11 GMT** (p2: `instante_peak_cuadratico_dias`, `fecha_hora_peak_cuadratico`).
* **Caudal máximo:** P₂(2,3828) = **5650,9958 m³/s** (p2: `caudal_peak_cuadratico_m3_s`).

**Comparación:**
* La diferencia entre ambos peaks es de **0,0592 días** (≈ 1 h 25 min) y **113,3027 m³/s** (p2: `diferencia_instantes_dias`, `diferencia_caudales_m3_s`).
* Ambos cálculos son **interpolación**, pues 2,4419 ∈ [0, 3] y 2,3828 ∈ [1, 3] (p2: `peak_cubico`, `peak_cuadratico`).
* Ambos ubican el máximo en la mañana del 24 de junio; el modelo cúbico incorpora el inicio brusco de la crecida en t = 0 y estima un peak ligeramente mayor y más tardío.

---

## Pregunta 3 — Tasas de variación (Diferenciación numérica)

Fórmula central de 3 puntos:

f′(t) ≈ [f(t + h) − f(t − h)] / (2h)

### 3.1
**Pregunta:** Complete la tabla con la fórmula de 3 puntos central y h = 3 h. Indique en qué momento la lluvia fue más intensa.

**Respuesta:**
Ejemplo de cálculo: P′(6) = (23,6 − 1,4) / (2·3) = 3,7000 mm/h.

| t [h] | 6 | 18 | 30 | 54 | 78 |
|---|---|---|---|---|---|
| P′(t) [mm/h] | 3,7000 | 2,7167 | 2,4833 | 1,9333 | 4,5000 |

*(Tabla de `results/p3_intensidad_lluvia.csv`; p3: `intensidad_t6_mm_h`, `intensidad_t18_mm_h`, `intensidad_t30_mm_h`, `intensidad_t54_mm_h`, `intensidad_t78_mm_h`)*

La lluvia fue más intensa en **t = 78 h (25 de junio, 06:00)**, alcanzando **4,5000 mm/h** (p3: `tiempo_maxima_intensidad_h`).

---

### 3.2
**Pregunta:** Con el dato adicional de la Tabla 1, calcule P′(78) con h = 1 h y compárelo con el valor de h = 3 h. ¿Cuál representa mejor la intensidad a las 06:00 del 25 de junio y por qué?

**Respuesta:**
* Con h = 1 h:

  P′(78) = [P(79) − P(77)] / (2·1) = (148,7 − 141,5) / 2 = **3,6000 mm/h** (p3: `intensidad_t78_paso_1h_mm_h`)
* Con h = 3 h: P′(78) = **4,5000 mm/h** (diferencia de **0,9000 mm/h**) (p3: `intensidad_t78_paso_3h_mm_h`, `diferencia_pasos_mm_h`).

**¿Cuál representa mejor la intensidad a las 06:00?** La estimación con **h = 1 h (3,6000 mm/h)**, porque el error de truncamiento de la fórmula central es O(h²) y su ventana de evaluación (05:00 a 07:00) es mucho más local. En cambio, con h = 3 h la ventana (03:00 a 09:00) captura un pulso muy intenso previo a las 05:00 (P sube de 122,7 a 141,5 mm entre t = 75 y t = 77 h) y lo promedia, sobreestimando la intensidad puntual de las 06:00.

---

### 3.3
**Pregunta:** Convierta la mayor intensidad del inciso 1 en metros cúbicos de agua por hora que caían sobre toda la comuna de Talca.

**Respuesta:**
Con i máx = 4,5000 mm/h = 0,0045 m/h y superficie A = 232 km² = 232 000 000 m²:

Caudal de lluvia = 0,0045 m/h · 232 000 000 m² = **1 044 000,0000 m³/h** (p3: `volumen_por_hora_talca_m3_h`)

*(Como referencia, con la tasa puntual de h = 1 h equivaldría a 835 200,0000 m³/h).*

---

### 3.4
**Pregunta:** Complete la tabla de Q′(t) del río Maule con la fórmula central (h = 1 día). Indique qué día el río subió más rápido, qué día bajó más rápido y entre qué días Q′ cambia de signo. Relacione esto con el peak de la Pregunta 2.

**Respuesta:**
Ejemplo de cálculo: Q′(1) = (5481,77 − 1072,99) / (2·1) = 2204,3900 (m³/s)/día.

| t [días] | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Q′(t) [(m³/s)/día] | 2204,3900 | 884,2250 | −975,4700 | −1398,2450 | −775,1500 | −377,9350 | −261,3600 |

*(Tabla de `results/p3_derivada_caudal.csv`; p3: `derivada_caudal_dia1_m3_s_por_dia` … `derivada_caudal_dia7_m3_s_por_dia`)*

* **Subió más rápido:** Día **1** (23 de junio), con **+2204,3900 (m³/s)/día** (p3: `dia_subida_mas_rapida`).
* **Bajó más rápido:** Día **4** (26 de junio), con **−1398,2450 (m³/s)/día** (p3: `dia_bajada_mas_rapida`).
* **Cambio de signo y relación con P2:** Q′(t) pasa de positivo a negativo **entre los días 2 y 3** (p3: `cambio_de_signo_entre_dias`), señalando el paso de fase ascendente a descendente (un máximo local en Q(t)), lo que coincide directamente con el peak calculado en la Pregunta 2 en t\* = 2,4419 días.

---

## Pregunta 4 — ¿Cuántos metros cúbicos evacuó el Maule? (Integración de Newton-Cotes por tramos)

Se integra V = ∫ Q(t) dt, de t = 0 a t = 12, con paso h = 1 día = 86 400 s sobre los 13 nodos (t = 0, …, 12), donde Q₀ + Q₁₂ = 1072,99 + 1488,36 = 2561,35 m³/s.

### 4.1, 4.2, 4.3 y 4.4
**Preguntas:**
* **4.1:** Aproxime V con la regla del Trapecio aplicada en los 12 tramos y sumada.
* **4.2:** Aproxime V con la regla de Simpson aplicada en 6 bloques de 2 tramos ([0,2], [2,4], …, [10,12]).
* **4.3:** Aproxime V con la regla de Simpson 3/8 aplicada en 4 bloques de 3 tramos ([0,3], [3,6], [6,9], [9,12]).
* **4.4:** Aproxime V con la fórmula cerrada de Newton-Cotes de n = 4 aplicada en 3 bloques de 4 tramos ([0,4], [4,8], [8,12]).

**Respuestas:**

| Inciso y regla | Fórmula y reemplazo numérico | V [Mm³] |
|---|---|---|
| **4.1** Trapecio (12 tramos) | (h/2)·[Q₀ + 2·ΣQᵢ (i = 1..11) + Q₁₂] = 43 200 · (2561,35 + 2·29 416,72) | **2652,2549** |
| **4.2** Simpson 1/3 (6 bloques) | (h/3)·[Q₀ + 4·ΣQ impares + 2·ΣQ pares interiores + Q₁₂] = 28 800 · (30 215,65 + 4·15 589,57) | **2666,1292** |
| **4.3** Simpson 3/8 (4 bloques) | (3h/8)·[Q₀ + 3·ΣQ interiores no múltiplos de 3 + 2·(Q₃ + Q₆ + Q₉) + Q₁₂] = 32 400 · (19 603,21 + 3·20 895,79) | **2666,2148** |
| **4.4** Newton-Cotes n = 4 (3 bloques) | (2h/45)·[7·(Q₀ + Q₁₂) + 14·(Q₄ + Q₈) + 32·ΣQ impares + 12·(Q₂ + Q₆ + Q₁₀)] = 3840 · (87 770,41 + 498 866,24 + 106 062,12) | **2659,9633** |

*(Tabla de `results/p4_volumenes.csv`; p4: `volumen_trapecio_Mm3`, `volumen_simpson_Mm3`, `volumen_simpson_tres_octavos_Mm3`, `volumen_newton_cotes_cuatro_Mm3`; verificación NumPy del trapecio: `verificacion_numpy_trapecio_Mm3`)*

---

### 4.5
**Pregunta:** A su resultado del inciso 2 réstele el volumen que el río habría llevado igual sin temporal (268,15 m³/s durante 12 días). Compare ese exceso con la capacidad del embalse Colbún, 1.544 millones de m³, y expréselo como porcentaje.

**Respuesta:**
* **Volumen base sin temporal:**

  V base = 268,15 m³/s · 12 días · 86 400 s/día = 278 017 920 m³ = **278,0179 Mm³** (p4: `volumen_base_sin_temporal_Mm3`)
* **Exceso evacuado por el temporal:**

  V exceso = 2666,1292 − 278,0179 = **2388,1113 Mm³** (p4: `exceso_Mm3`)
* **Comparación con embalse Colbún (1544 Mm³):**

  Porcentaje = 2388,1113 / 1544 · 100 % = **154,6704 %** (p4: `exceso_porcentaje_colbun`)

El exceso escurrido durante esos 12 días equivale a más de **1,54 veces** la capacidad total del embalse Colbún.

---

## Pregunta 5 — Metros cúbicos llovidos sobre Talca y análisis crítico

### 5.1
**Pregunta:** Calcule el volumen total de agua que cayó sobre la comuna de Talca en los 4 días (use P(96) y la superficie de 232 km²). Exprese el resultado en m³ y en piscinas olímpicas de 2.500 m³.

**Respuesta:**
Con P(96) = 155,8 mm = 0,1558 m y A = 232 000 000 m²:

V total = 0,1558 m · 232 000 000 m² = **36 145 600,0000 m³** (p5: `volumen_total_talca_m3`)

Piscinas olímpicas = 36 145 600 / 2500 = **14 458,2400 piscinas olímpicas** (p5: `cantidad_piscinas_olimpicas`)

---

### 5.2
**Pregunta:** Usando su P(48) estimado en la Pregunta 1, calcule cuántos mm llovieron el 23 y el 24 de junio. Luego repítalo con el valor real (82,4 mm) y diga cuánto cambia cada día.

**Respuesta:**
Con P(24) = 54,6 mm y P(72) = 114,8 mm:

| Día | Con P(48) estimado (82,9100 mm) | Con P(48) real (82,4000 mm) | Cambio (Real − Estimado) |
|---|---|---|---|
| **23 de junio** (P(48) − P(24)) | **28,3100 mm** | **27,8000 mm** | **−0,5100 mm** |
| **24 de junio** (P(72) − P(48)) | **31,8900 mm** | **32,4000 mm** | **+0,5100 mm** |

*(p5: `lluvia_dia_23_estimada_mm`, `lluvia_dia_24_estimada_mm`, `lluvia_dia_23_real_mm`, `lluvia_dia_24_real_mm`, `cambio_dia_23_mm`, `cambio_dia_24_mm`)*

El error de estimación en P(48) se traslada con la misma magnitud (0,5100 mm) y signos opuestos a cada jornada, manteniendo inalterado el acumulado de ambos días (60,2000 mm).

---

### 5.3
**Pregunta:** Explique por qué P(96) − P(0) es la integral de la intensidad i(t) entre 0 y 96 h, y qué relación tiene esto con la Pregunta 3 y la Pregunta 4.

**Respuesta:**
Dado que la intensidad de lluvia se define como la tasa de variación instantánea de la precipitación acumulada, i(t) = P′(t), el **Teorema Fundamental del Cálculo** establece que:

∫ i(t) dt (de 0 a 96) = ∫ P′(t) dt (de 0 a 96) = P(96) − P(0) = 155,8 − 0 = 155,8 mm

**Relación con P3 y P4:** En la Pregunta 3 se aplicó **diferenciación numérica** para pasar de una cantidad acumulada o estado (P(t) y Q(t)) a su tasa instantánea de cambio (i(t) y Q′(t)), mientras que en las Preguntas 4 y 5 se realizó el proceso inverso mediante **integración**, recuperando volúmenes acumulados a partir de tasas de flujo o intensidad.

---

### 5.4
**Pregunta:** En no más de 6 líneas: ¿cuál de los volúmenes de la Pregunta 4 le parece más confiable y por qué? Considere el orden del error de cada fórmula y que la Tabla 2 contiene promedios diarios y no mediciones instantáneas.

**Respuesta:**
El más confiable es **Simpson 1/3 (2666,1292 Mm³)** (p4: `volumen_simpson_Mm3`): tiene error de orden O(h⁴), superando al Trapecio (O(h²)), que subestima cerca de 0,5 % en la curvatura del peak. Simpson 3/8 también es O(h⁴) y entrega prácticamente el mismo valor (diferencia < 0,01 %). Aunque Newton-Cotes n = 4 es O(h⁶) en teoría, exige gran suavidad; como los datos son promedios diarios modelados con un salto abrupto entre los días 0 y 2 (y no mediciones continuas instantáneas), polinomios de grado 4 introducen leve oscilación sin ganancia real. Además, la dispersión entre reglas (< 0,6 %) es menor que la incertidumbre propia del modelo hidrológico.

---

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué usé de la respuesta | Cómo lo verifiqué |
|---|---|---|---|---|---|
| 1 | P1 (1.1–1.4) | Claude (Sonnet 5.5) | "revisa p1_newton.py y dime si las diferencias divididas y el error de P(48) estan bien" | La estructura de `p1_newton.py` y el cálculo de diferencias divididas y error en `t = 48` | Contrasté `P(48)` con `numpy.polyfit` y revisé a mano el signo opuesto entre error estimado y real; al inicio la IA había dejado el error estimado como positivo sin destacar el choque de signo con el error real |
| 2 | P2 (2.1–2.4) | Claude (Sonnet 5.5) | "corrige esto en p2_vandermonde_lagrange.py, la fecha del peak y la comparacion con grado 2" | La resolución del sistema de Vandermonde, evaluación con Lagrange y cálculo del peak en grado 3 y grado 2 | Evalué Lagrange en `t = 2,5` para confirmar igualdad con Vandermonde y revisé el filtro de raíces; en un primer borrador evaluaba la raíz descartada y había que ajustar bien la conversión de días decimales a fecha y hora |
| 3 | P3 (3.1–3.4) | Claude (Sonnet 5.5) | "revisa los errores y corrige p3_derivacion.py, sobre todo h=1 vs h=3 y el cambio de signo" | La fórmula central de 3 puntos para `P'(t)` y `Q'(t)`, conversión a `m³/h` y detección del cambio de signo | Verifiqué a mano `P'(6)` y `Q'(1)` y contrasté el cambio de signo entre días 2 y 3 con el peak de P2; al principio la IA explicaba de forma muy superficial por qué `h = 1 h` es mejor que `h = 3 h` en `t = 78` |
| 4 | P4 y P5 (4.1–5.4) | Claude (Sonnet 5.5) | "ve el final del archivo y revisa p4_integracion.py, p5_volumenes.py y el cierre de informe.md" | Las reglas compuestas de integración por bloques (`h = 86.400 s`), el exceso frente a Colbún y los cálculos de lluvia en Talca | Comparé Trapecio con `numpy.trapezoid` y revisé conversiones (`mm`, `m³`, `Mm³`); la IA tendía a resumir en exceso la relación con el Teorema Fundamental del Cálculo y omitía matices sobre promedios diarios |
| 5 | Informe y H2 | Claude (Sonnet 5.5) | "acorta las respuestas del informe y deja los datos claros sin divagar tanto, ademas pon las formulas como corresponde" | Ajustes de concisión y formato de tablas/resultados en `informe.md` | Leí el informe de corrido sin mirar el código y anoté el límite de trabajar con datos modelados/promedios diarios; al recortar texto, la IA casi deja respuestas abiertas (P1.4, P3.2, P5.4) demasiado cortas para el criterio H1 |