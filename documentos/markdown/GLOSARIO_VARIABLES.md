# Glosario de variables — Inducción electromagnética

Análisis vigente: [Python ponderado](../../analisis/analisis_induccion.py), [informe](../../main.tex) y [bitácora](BITACORA_UNICA.md). El notebook conserva el ajuste ordinario anterior. La guía de tres modelos es un antecedente; actualmente se usan dos.

## Datos y estadística

| Variable Python | Símbolo | Significado | Unidad / forma |
|---|---|---|---|
| `positivos`, `negativos` | — | Tablas de entrada: ángulo y dos repeticiones | 11 × 3; °, mV, mV |
| `theta` | $\theta_i$ | Ángulo nominal de cada medición | °; 11 valores |
| `Vmax`, `Vmin` | $V_{\max,ij}$, $V_{\min,ij}$ | Dos extremos por ángulo; mínimos con signo negativo | mV; 11 × 2 |
| `N` | $n$ | Número de repeticiones (2) | adimensional |
| `Vmax_prom`, `Vmin_prom` | $\overline V_{\max}$, $\overline V_{\min}$ | Promedios por ángulo | mV; 11 valores |
| `var_max`, `var_min` | $\sigma_V^2$ | Varianza con denominador n | mV² |
| `sigma_max`, `sigma_min` | $\sigma_V$ | Desviación estándar | mV |
| `dVmax_est`, `dVmin_est` | $\delta V_{\rm est}$ | Error estándar: $\sigma_V/\sqrt n$ | mV |
| `dV_res` | $\delta V_{\rm res}$ | Piso nominal de resolución 0,01; no caracteriza toda la incertidumbre instrumental | mV |
| `dVmax`, `dVmin` | $\delta V$ | Mayor entre error estándar y piso nominal; argumento `sigma` del ajuste | mV |
| `dtheta` | $\delta\theta$ | Incertidumbre angular (0,5); se grafica, no se pondera directamente | ° |

## Modelos, parámetros y residuos

| Variable | Símbolo | Significado | Unidad / forma |
|---|---|---|---|
| `modelo1`, `modelo2` | $f_1,f_2$ | $A\sqrt{\sin\theta}$; $A\sqrt{\sin\theta}+b$ | salida en mV |
| `A` | $A$ | Escala de la dependencia angular | mV |
| `b` | $b$ | Intercepto empírico | mV |
| `param1_max`, `param2_min`, etc. | $p_j$ | Parámetros ajustados | mV |
| `cov1_max`, `cov2_min`, etc. | $C_{jk}$ | Matriz de covarianza | mV² |
| `dparam1_max`, `dparam2_min`, etc. | $\delta p_j$ | Raíz de la diagonal de C; error estándar formal | mV |
| `Vmax_modelo1`, `Vmin_modelo1`, etc. | $f(\theta_i)$ | Modelo evaluado en ángulos medidos | mV |
| `res1_max`, `res1_min`, etc. | $r_i$ | Dato menos modelo | mV |
| `S1_max`, `S1_min`, etc. | $S$ | Suma cuadrática sin ponderar, diagnóstico | mV² |
| `chi1_max`, `chi1_min`, etc. | $\chi^2$ | $\sum_i (r_i/\delta V_i)^2$; cantidad minimizada | adimensional |
| `theta_curva` | — | Ángulos para graficar dentro del intervalo medido | ° |

`curve_fit` recibe función, ángulos, voltajes e incertidumbres `sigma`. El peso implícito es $w_i=1/(\delta V_i)^2$; no se introduce un peso manual adicional. `absolute_sigma=True` usa las incertidumbres suministradas para la covarianza formal, sin escalarla por $\chi^2/(11-k)$. Dado el elevado χ² reducido, los errores formales no representan la incertidumbre real completa. Se conservan los residuos en mV. El número del nombre identifica el modelo; `_max` y `_min` distinguen las series.

## Predicciones y gráficos

| Variable | Símbolo | Significado | Unidad / forma |
|---|---|---|---|
| `theta_pred` | $\theta_*$ | Ángulos de extrapolación (20 y 25) | ° |
| `u` | $\sqrt{\sin\theta_*}$ | Variable auxiliar | adimensional |
| `J1`, `J2` | $J$ | Derivadas respecto de parámetros; una fila por ángulo | 2 × 1 o 2 × 2 |
| `pred1_max`, `pred2_min`, etc. | $f(\theta_*)$ | Voltajes predichos | mV |
| `dpred1_max`, `dpred2_min`, etc. | $\delta f$ | Raíz de la diagonal de $JCJ^T$, incertidumbre formal de curva | mV |
| `theta_ext` | — | Ángulos para dibujar extrapolación | ° |

La incertidumbre de extrapolación solo propaga los parámetros a ángulo fijo, incluida su covarianza; no comprende error del modelo, incertidumbre angular ni dispersión de nuevas mediciones. `modelos`, `titulos`, `params_max`, `params_min`, `res_max` y `res_min` guardan las dos alternativas en el mismo orden. `i` recorre 0 y 1. `fig` y `ax` son figura y ejes; `eje` aplica formato. `carpeta` y `figuras` son rutas. En los gráficos de comparación, el panel izquierdo muestra datos y ajustes; el derecho, residuos. En extrapolación, el izquierdo muestra máximos y el derecho magnitudes de mínimos.

## Símbolos físicos

| Símbolo | Significado | Unidad |
|---|---|---|
| $x$, $d$ | Distancia recorrida desde la liberación y distancia al centro | m |
| $a$, $g$ | Aceleración del carrito y gravitatoria | m/s² |
| $v$ | Rapidez | m/s |
| $N_{\rm esp}$ | Vueltas de la captadora | adimensional |
| $\Phi_B$ | Flujo magnético por vuelta | Wb |
| $\mathcal E$ | Fuerza electromotriz inducida | V |
| $B$, $B_0$ | Campo magnético y campo central de Helmholtz | T |

El `N` estadístico no representa vueltas; el `A` del modelo no representa área; el intercepto `b` no es un coeficiente de resistencia viscosa.

## Cifras significativas

Según la convención oral del profesor, la incertidumbre se expresa con una cifra significativa y el valor en la misma posición decimal. Los cálculos, ajustes, pesos y barras de error usan los datos sin redondear. La tabla de extremos conserva los dígitos registrados por trazabilidad. Los errores pequeños del ajuste ponderado son formales, no una afirmación de exactitud instrumental.
