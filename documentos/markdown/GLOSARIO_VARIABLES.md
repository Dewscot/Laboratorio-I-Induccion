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
| `param1_max`, `param2_min`, etc. | $p_j$ | Parámetros de cada modelo y serie | según parámetro |
| `cov1_max`, `cov2_min`, etc. | $C_{jk}$ | Matriz de covarianza del ajuste | producto de unidades |
| `dparam1_max`, `dparam2_min`, etc. | $\delta p_j$ | Raíz de la diagonal de la covarianza | según parámetro |
| `Vmax_modelo1`, `Vmin_modelo1`, etc. | $f(\theta_i)$ | Predicciones en los ángulos medidos | mV |
| `res1_max`, `res1_min`, etc. | $r_i$ | Dato menos predicción | mV |
| `S1_max`, `S1_min`, etc. | $\sum_i r_i^2$ | Suma cuadrática de residuos | mV² |
| `theta_curva` | — | 200 ángulos para dibujar las curvas | ° |

El número identifica el modelo; `_max` y `_min` distinguen máximos y magnitudes de mínimos. `resultados` reúne promedios e incertidumbres; `comparacion` reúne las sumas cuadráticas. Los arreglos `ajustes1`, `ajustes2` y `ajustes3` se construyen solo al exportar tablas.

## Cómo leer el ciclo de las figuras

`modelos`, `titulos`, `params_max`, `params_min`, `res_max` y `res_min` reúnen los resultados de los tres modelos en el mismo orden. `i` recorre las posiciones 0, 1 y 2. `modelo` es la función seleccionada; `curva_max` y `curva_min` son sus valores para `theta_curva`. `fig` es la figura completa; `ax[0]` es el panel de datos y ajustes y `ax[1]` el de residuos. `eje` recorre ambos paneles para aplicar el mismo formato. `carpeta` y `figuras` son rutas, no magnitudes físicas.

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
