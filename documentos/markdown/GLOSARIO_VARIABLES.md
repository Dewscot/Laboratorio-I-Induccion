# Glosario de variables — Inducción electromagnética

Complemento de la [justificación de los tres modelos](../../.latex-build/justificacion_formulas/Justificacion_tres_modelos_induccion.pdf), el [notebook](../../analisis/analisis_induccion.ipynb) y el [Python del apéndice](../../analisis/analisis_induccion.py). Permite relacionar las variables del código con las fórmulas, sin repetir las deducciones.

## Datos y estadística

| Variable Python | Símbolo | Significado | Unidad / forma |
|---|---|---|---|
| `positivos`, `negativos` | — | Tablas de entrada: ángulo y dos repeticiones | 11 × 3; °, mV, mV |
| `theta` | $\theta_i$ | Ángulo nominal de cada medición | °; 11 valores |
| `Vmax`, `Vmin` | $V_{\max,ij}$, $V_{\min,ij}$ | Extremos de las dos repeticiones por ángulo; mínimos con signo negativo | mV; 11 × 2 |
| `N` | $N$ | Número de repeticiones por ángulo (2) | adimensional |
| `Vmax_prom`, `Vmin_prom` | $\overline V_{\max}$, $\overline V_{\min}$ | Promedios por ángulo | mV; 11 valores cada uno |
| `var_max`, `var_min` | $\sigma_V^2$ | Varianza de las repeticiones (denominador N) | mV² |
| `sigma_max`, `sigma_min` | $\sigma_V$ | Desviación estándar de las repeticiones | mV |
| `dVmax_est`, `dVmin_est` | $\delta V_{\rm est}$ | Error estándar del promedio: $\sigma_V/\sqrt N$ | mV |
| `dV_res` | $\delta V_{\rm res}$ | Piso nominal de resolución adoptado (0,01); no equivale a la incertidumbre instrumental completa | mV |
| `dVmax`, `dVmin` | $\delta V$ | Mayor entre el error estándar y el piso nominal | mV |
| `dtheta` | $\delta\theta$ | Incertidumbre angular adoptada (0,5) | ° |

## Modelos, parámetros y residuos

| Variable | Símbolo | Significado | Unidad / forma |
|---|---|---|---|
| `modelo1`, `modelo2`, `modelo3` | $f_1,f_2,f_3$ | $A\sqrt{\sin\theta}$; $A\sqrt{\sin\theta}+b$; $m\theta+c$ | salida en mV |
| `A` | $A$ | Escala de la dependencia con raíz de seno | mV |
| `b` | $b$ | Intercepto del modelo 2; corrección empírica | mV |
| `m` | $m$ | Pendiente del modelo lineal, no masa del carrito | mV/° |
| `c` | $c$ | Intercepto del modelo lineal | mV |
| `voltaje`, `dvoltaje` | $y_i,\delta V_i$ | Serie de promedios que se ajusta (máximos o magnitudes de mínimos) y sus incertidumbres | mV |
| `parametros` | $p_j$ | Arreglo devuelto por `curve_fit`: A; A y b; o m y c | según parámetro |
| `covarianza` | $C_{jk}$ | Matriz de covarianza formal de los parámetros | producto de unidades de $p_j,p_k$ |
| `dparametros` | $\delta p_j=\sqrt{C_{jj}}$ | Incertidumbres estándar formales de los parámetros | misma unidad que cada parámetro |
| `voltaje_modelo` | $f(\theta_i)$ | Predicción evaluada en los 11 ángulos medidos | mV |
| `residuos` | $r_i=y_i-f(\theta_i)$ | Diferencias con signo entre datos y modelo | mV |
| `S` | $\sum_i r_i^2$ | Suma cuadrática de residuos, cantidad minimizada en el ajuste | mV² |
| `theta_curva` | — | 200 ángulos para dibujar suavemente el modelo, no nuevas mediciones | ° |

En el notebook, `ajustes1`, `ajustes2` y `ajustes3` contienen los resultados de ambas series: parámetros, incertidumbres, suma cuadrática y residuos. Los sufijos `_max` y `_min` identifican las series, y el número identifica el modelo. `resultados` reúne los promedios y sus incertidumbres; `comparacion` reúne las seis sumas cuadráticas.

## Cómo leer el ciclo de las figuras

`modelos` y `titulos` contienen las tres funciones y sus nombres. `series` reúne, para cada serie, voltaje medio, incertidumbre, marcador, color y etiqueta. `i` identifica el modelo; `fig` es la figura y `ax[0]`, `ax[1]` son sus paneles (ajuste y residuos). `eje` recorre los paneles para aplicar el mismo formato. `carpeta` y `figuras` son rutas, no magnitudes físicas.

## Símbolos físicos de la deducción

| Símbolo | Significado | Unidad |
|---|---|---|
| $s$, $d$ | Distancia recorrida desde la liberación y distancia al centro de bobinas | m |
| $a$, $g$ | Aceleración del carrito y gravitatoria | m/s² |
| $v$ | Rapidez del carrito | m/s |
| $N_{\rm esp}$ | Número de vueltas de la captadora (en Faraday-Lenz suele escribirse $N$) | adimensional |
| $\Phi_B$ | Flujo magnético por vuelta | Wb |
| $\mathcal E$ | Fuerza electromotriz inducida | V |
| $B$, $B_0$ | Campo magnético y campo central de Helmholtz | T |

El `N` del código estadístico es el número de repeticiones, **no** las vueltas de la espira. El `A` de los modelos es un coeficiente de voltaje, no el área de la espira. `m` es la pendiente del modelo 3, no la masa. El intercepto `b` no es un coeficiente de resistencia viscosa.

## Cifras significativas

Convención oral del profesor recordada por el grupo: expresar la incertidumbre con **una cifra significativa**, sin excepciones adoptadas en este trabajo. Redondear luego el valor a la misma posición decimal que la incertidumbre. Ejemplo: $5{,}7342575\pm0{,}079162\ldots$ mV se presenta como $5{,}73\pm0{,}08$ mV. El cálculo, el ajuste y las barras de error usan los números sin ese redondeo. Los TXT originales y la tabla de extremos conservan los dígitos registrados para trazabilidad, no como afirmación de exactitud.
