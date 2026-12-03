# Bitácora única — Experimento de inducción en plano inclinado

**Creación:** 1 de noviembre de 2026. **Última actualización:** 1 de diciembre de 2026.

**Documento de trabajo:** desde esta fecha concentra las decisiones, el modelo, la instrumentación, los resultados y los pendientes. Se actualizará conforme avance el experimento.

## Índice y documentos de consulta

Todos los Markdown del proyecto se guardan en esta carpeta. Los comandos y
las rutas escritas como código se ejecutan desde la raíz del proyecto; los
enlaces clicables ya están adaptados a esta ubicación.

- [Estado actual y objetivo](#2-estado-actual-y-objetivo).
- [Montaje y parámetros](#3-montaje-y-geometría-de-referencia).
- [Modelo físico y análisis](#4-marco-teórico-integrado).
- [Pendientes](#8-pendientes-de-trabajo).
- [Historial de avances y decisiones](#10-historial-de-avances-y-decisiones): las entradas finales sustituyen las decisiones anteriores cuando hay correcciones.
- [Instrucciones del análisis](#instrucciones-del-análisis).
- [Guía del proyecto y compilación](README_PROYECTO.md).
- [Simulador web: uso y supuestos](README_SIMULACION_WEB.md).
- [Simulador anterior: instrucciones y geometría](SIMULACION.md).
- [Marco teórico inicial](marco_teorico_experimento_plano_inclinado_faraday.md).

**Criterio vigente (03-12-2026; prevalece sobre las entradas anteriores):**
tras la exposición del 02-12, se incorporan los dos puntos solicitados por los docentes: ajustes ponderados y predicciones del modelo. Se conservan las 22 pasadas, los TXT y CSV, el criterio de incertidumbres y los dos modelos $A\sqrt{\sin\theta}$ y $A\sqrt{\sin\theta}+b$. El análisis vigente se ejecuta con `analisis/analisis_induccion.py`, usando `sigma=dV` y `absolute_sigma=True`, como en `MMCP.ipynb` de clases. Los residuos se conservan en mV; la comparación usa $\chi^2=\sum(r_i/\delta V_i)^2$. Se extrapola hasta 60° y se muestra un ejemplo numérico en el texto, sin incertidumbres de predicción. La Tabla 4 presenta solo χ² reducido. El notebook no se modifica por decisión del usuario: es referencia del ajuste ordinario anterior y no debe ejecutarse para generar el informe corregido. Consultar [README](README_PROYECTO.md) y la última entrada del historial. El [glosario](GLOSARIO_VARIABLES.md) se conserva como referencia de estudio.

**Estado de entrega (03-12-2026):** exposición realizada satisfactoriamente según el grupo. Etapa 7 preparada localmente sobre `dde7d18`: script ejecutado, tablas y figuras regeneradas, informe de nueve páginas compilado y revisado. Pendiente revisión grupal, incorporación a Git y reentrega a los docentes. No se modificaron las mediciones ni se archivaron archivos históricos.

**Para retomar el trabajo (incluido Codex):** leer primero el estado actual
de la sección 2, la metodología de la sección 4.7, los pendientes de la
sección 8 y la última entrada del historial. Los programas y PDF del 29-11
son antecedentes, no resultados definitivos; no regenerarlos como si fueran
el nuevo análisis. No sobrescribir el trabajo de otro integrante sin revisar
los cambios recientes en Git.

## 1. Procedencia y forma de actualizar

Esta es la **única bitácora activa** del proyecto. Reúne las bitácoras del
osciloscopio (28-10) y la simulación web (01-11), la consulta sobre la bobina de
galletera (01-11) y los avances y aclaraciones del 03-11. El historial incluye también el
análisis y la preparación del informe ampliado del 29-11.

Los tres registros anteriores se conservan íntegros en un solo
[respaldo histórico ZIP](../archivo/antecedentes_2026-11-03.zip).
Se retiraron sus copias sueltas de la raíz para evitar duplicación. El respaldo
conserva su redacción original y puede describir modelos ya reemplazados.

También se consultaron el [marco teórico](marco_teorico_experimento_plano_inclinado_faraday.md),
[main.pdf](../../main.pdf), el [README del proyecto](README_PROYECTO.md) y las
[instrucciones del simulador](README_SIMULACION_WEB.md). Estos documentos cumplen
funciones distintas de la bitácora; las nuevas decisiones y avances se registran aquí.

Al actualizar:

1. Cambiar la fecha de última actualización y añadir una entrada fechada al historial.
2. Actualizar la sección correspondiente y los pendientes; conservar en el historial las decisiones reemplazadas y el motivo.
3. Distinguir entre **aclaración del montaje**, **supuesto**, **predicción simulada** y **medición real**. Registrar unidades e incertidumbres cuando haya mediciones.
4. Vincular los datos, fotografías, vídeos o archivos que respalden cada resultado.

## 2. Estado actual y objetivo

El experimento estudia la relación entre inclinación del riel, velocidad del carrito, variación de flujo y señal inducida en una captadora móvil:

$$
\theta\longrightarrow a\longrightarrow v\longrightarrow
\frac{d\Phi_B}{dt}\longrightarrow\mathcal E\longrightarrow V,\ I.
$$

El marco teórico original planteaba estudiar corriente inducida. La propuesta de `main.pdf`, leída el 03-11, toma como observable el máximo absoluto del voltaje respecto de la línea base: **U_pk = max |V(t) − V₀|**. Se propone compararlo con √sen θ y, si se mide la rapidez por vídeo, también con v. **El osciloscopio mide voltaje entre sus terminales**: para informar corriente se debe especificar la resistencia o el método de conversión. Falta concretar el circuito real y confirmar el protocolo de medición.

El 04-11 el usuario informó que, en el último laboratorio, el voltaje era demasiado pequeño para distinguirlo claramente del ruido y las interferencias. No se aportaron trazas, amplitudes, duración del pulso ni ajustes confirmados del osciloscopio. Los resultados del simulador son predicciones. Las verificaciones de software del 03-11 se detallan en el historial; no equivalen a una validación experimental.

### Antecedente: estado al 01-12-2026 (previo a la etapa 7)

El trabajo experimental está realizado; la prioridad es terminar un informe
sencillo y defendible para la presentación del miércoles 2 de diciembre.
El documento principal será [main.tex](../../main.tex). Se aprovecharán los
diagramas, las aclaraciones del montaje y la estructura del apéndice de
[main_ampliado.tex](../../main_ampliado.tex), sin adoptar su análisis conjunto
de magnitudes ni sus predicciones mecánicas complejas.

- Se utilizaron el RIGOL DHO804 y la señal `MATH1V` (filtrado digital de CH1).
  El grupo confirma que detuvo la adquisición con STOP y exportó mediante
  la opción **Screen**, no Memory. El CSV de 10°, repetición 2, tiene 999
  muestras válidas de MATH1V, con paso temporal de 1 ms; la ventana exportada
  es de aproximadamente 1 s. No hay evidencia de adquisición posterior a STOP.
- Dos repeticiones por ángulo nominal entero de 5° a 15°. Para 5°–9°,
  `Rep1.1` y `Rep2.1` (tras recentrar el riel); para 10°–15°, `Rep1` y `Rep2`.
  El ángulo nominal de 12° se realizó a 12,5° por limitaciones del montaje;
  se conserva 12° en el análisis principal y se declara esa desviación conocida.
- Los archivos de entrada del análisis son
  [positivos directos](../../analisis/picos_positivos_directos.txt) y
  [negativos directos](../../analisis/picos_negativos_directos.txt), con 11
  filas y tres columnas: ángulo (grados), repetición 1 (mV), repetición 2 (mV).
  Se conservan los signos en los datos originales y en las tablas.
- El observable es el máximo del **monte** y el mínimo del **valle** de
  inducción, no necesariamente el máximo o mínimo global de todo el registro.
  En el informe se empleará «voltaje máximo» y «voltaje mínimo».
- No se aplicará suavizado adicional ni corrección de línea base a los valores
  utilizados. Se ajustarán por separado $\overline V_{\max}$ y
  $|\overline V_{\min}|$; no se promediarán los cuatro extremos juntos.
- El notebook genera cuatro tablas y tres figuras PDF (los dos modelos y la perturbación de 10°). El script del apéndice reproduce los cuatro ajustes y guarda las dos figuras de comparación.

### Antecedente: estado del informe y análisis al 29-11-2026

El informe de presentación es [main_ampliado.tex](../../main_ampliado.tex), creado
como copia de `main.tex`; **el original se conservó intacto**. El PDF vigente
está en [entregables/main_ampliado.pdf](../../entregables/main_ampliado.pdf) y tiene
**cinco páginas: tres de informe y dos de apéndice de código**. Esta sesión procesó datos existentes y corrigió la documentación;
no se realizaron nuevas mediciones en el laboratorio.

La serie experimental ya disponible utiliza el **RIGOL DHO804**, registros
CH1 y `MATH1V`, y dos pasadas por ángulo entre 5° y 15°. A petición del usuario
se unificó la comparación: se toman los valores absolutos de ambos extremos
y se promedian cuatro magnitudes por ángulo, dos lóbulos de cada pasada:

$$
M_i=\frac14\sum_{j=1}^{2}\left(|V_{+,ij}|+|V_{-,ij}|\right).
$$

Los once promedios y los 44 extremos individuales aparecen en los gráficos.
**Tomar valores absolutos no demuestra igualdad exacta de los lóbulos**;
los datos conservan sus diferencias. La predicción física usa el mismo
criterio: promedio de las magnitudes de sus dos extremos.

Los antecedentes de señal débil, Hameg y filtro pendiente de ensayo corresponden
a la preparación de octubre y principios de noviembre. El estado actual del
informe incorpora los registros experimentales, el RC externo y el análisis
que se detallan a continuación y en la entrada del 29-11 del historial.

## 3. Montaje y geometría de referencia

| Elemento | Estado documentado |
| --- | --- |
| Bobinas grandes | El usuario aclaró que están a los costados del riel, no arriba y abajo. |
| Campo del modelo | Dos anillos circulares fijos, con eje común transversal al avance y corrientes iguales del mismo sentido. |
| Captadora del modelo web | Circular, con vueltas coincidentes y sin núcleo; vertical en el plano longitudinal del riel, con normal transversal. Valores iniciales: unas 50 vueltas y radio medio de 4 cm, según el usuario. Orientación real en el carrito pendiente de confirmar. |
| Trayectoria del modelo | Centrada en el plano medio entre las bobinas. Pendiente de contrastar con el montaje. |
| Giro del riel | Se supone un pivote en el centro de las bobinas. Pendiente de confirmar. |
| Recorrido simulado | Riel de 1,50 m; centro de bobinas en $s=0,75\ \mathrm m$. No equivale a una medida nueva del aparato. |

En esta geometría la captadora gira dentro del plano medio y su normal conserva la dirección transversal. **No corresponde añadir el factor $\cos\theta$ del modelo anterior con campo vertical y espira paralela al riel.** Si la captadora real está acostada o el cruce no está centrado, debe revisarse el flujo.

El programa anterior, [simulacion_induccion.py](../../simulacion_induccion.py), se conserva como referencia de otra geometría, con campo uniforme de bordes definidos. La versión web se basa en el modelo lateral de [Simulación 2](../../Simulacion%202/simulacion_induccion_helmholtz.py), documentado en [SIMULACION_HELMHOLTZ.md](../../Simulacion%202/SIMULACION_HELMHOLTZ.md).

### Parámetros del montaje usados en el informe ampliado

| Parámetro | Valor y condición |
| --- | --- |
| Captadora | Aproximadamente **90 vueltas**, radio **4 cm**; corrección del usuario respecto de las 50 vueltas provisionales. |
| Bobinas grandes | Aproximadamente **125 vueltas por bobina**, radio **20 cm** y separación **20 cm**; valores aproximados aportados por el usuario. |
| Resistencia de cada bobina grande | Aproximadamente **1 Ω**; no confundir con la resistencia propia de la captadora. |
| Conexión | Dos ramas en paralelo con terminales de referencia invertidos en una bobina; la suma de campos depende también del sentido de bobinado y de la orientación. |
| Corriente | **3,42 A interpretados como total de la fuente**; con resistencias iguales se estiman **1,71 A por bobina**. Sigue siendo necesario verificar el punto de lectura de la corriente. |
| Campo experimental estimado | Aproximadamente **1 mT**, intervalo consignado **1,00–1,05 mT**. El usuario corrigió su recuerdo de 1,2 mT: ese valor fue retirado del informe y de la comparación vigente. |
| Campo central de Helmholtz | **0,961 mT**, predicción con 125 vueltas, 20 cm y 1,71 A por bobina. |
| Distancia desde liberación hasta el centro | **0,60 m** en el informe; no usar los 0,75 m del ejemplo del simulador web. |
| Filtro externo | **R = 1 kΩ**, **C = 1 µF**, salida sobre el capacitor; **τ = 1 ms**, **fc ≈ 159 Hz**. |
| Instrumento de los registros | RIGOL DHO804; se analiza `MATH1V`, traza de filtrado digital de CH1. El informe documenta un ajuste de corte de **5 kHz**. |

El simulador web conserva sus valores iniciales históricos de 50 vueltas y
radio de 4 cm: **no fue actualizado en esta sesión**. Los parámetros anteriores
se aplican al análisis ampliado, no automáticamente a la web. La resistencia
propia de la captadora y la caracterización de las incertidumbres siguen pendientes.

### Captadora provisional y preparación

- Datos provisionales aportados el 03-11 (antecedente histórico): aproximadamente **50 vueltas**, **radio de 4 cm**
  (diámetro de 8 cm) y continuidad del alambre confirmada por él. No se informó
  el método de comprobación ni una resistencia medida.
- [Fotografía de la captadora](../../figuras/captadora%20provisional.jpeg): bobinado
  aproximadamente circular, deformable, sin núcleo visible. La foto no permite
  contar vueltas ni verificar dimensiones o aislamiento.
- Área aproximada por vuelta: **A = πr² ≈ 0,00503 m² = 50,3 cm²**.
- Mantener las vueltas juntas como un anillo compacto, con centro abierto.
  El flujo atraviesa la superficie encerrada por cada vuelta; no hace falta
  cubrir el disco con alambre ni convertir el bobinado en una espiral plana.
- Acomodar las vueltas aproximadamente en un mismo plano y fijarlas a un
  soporte rígido y aislante, conservando su forma durante el descenso. Esto
  fue recomendado; no se ha confirmado su implementación.
- Continuidad significa que existe un camino conductor entre los extremos
  recorriendo el devanado. No demuestra por sí sola ausencia de cortocircuitos
  entre vueltas. Para medir, las puntas deben contactar cobre; si hay esmalte,
  retirarlo solo en los extremos de conexión. Queda pendiente medir R propia.

## 4. Marco teórico integrado

### 4.1. Movimiento del carrito

Con eje $x$ paralelo al riel, sentido positivo hacia abajo y sin pérdidas:

$$
ma=mg\sin\theta,\qquad a=g\sin\theta,
$$
$$
x(t)=x_0+v_0t+\tfrac12at^2,\qquad v(t)=v_0+at.
$$

La masa se cancela en esta aproximación. Para una distancia fija $L$ desde la liberación hasta una posición de referencia:

$$
v_f=\sqrt{v_0^2+2gL\sin\theta}.
$$

Si parte del reposo, $v_f=\sqrt{2gL\sin\theta}$. Aquí $L$ es la distancia hasta esa posición, no necesariamente toda la longitud del riel. La web usa $g=9,81\ \mathrm{m/s^2}$, $s_0=0$ y $v_0=0$.

Si hay una fuerza resistiva $F_r$, el balance pasa a $ma=mg\sin\theta-F_r$. Rozamiento, rodadura, inercia de las ruedas y fuerzas de los cables pueden modificar la velocidad real.

### 4.2. Campo, flujo y fem

El flujo por una vuelta de la captadora es

$$
\Phi_B(x)=\iint_{S(x)}\vec B\cdot d\vec S.
$$

Para campo uniforme y superficie plana se reduce a $BA\cos\alpha$, donde $\alpha$ es el ángulo entre campo y normal, que no debe confundirse automáticamente con la inclinación $\theta$ del riel.

Un campo aproximadamente uniforme en la zona central no implica flujo constante durante toda la pasada: la captadora atraviesa regiones con distinto campo. La web integra Biot–Savart para los dos anillos y normaliza el resultado al campo central $B_0$ ingresado. **No calcula automáticamente $B_0$ a partir de corriente y vueltas de las bobinas grandes.** Desde el 03-11, el flujo por vuelta se integra sobre el disco circular con 24 nodos radiales de Gauss y 96 posiciones angulares. Se supone que todas las vueltas tienen el mismo radio y orientación, despreciando el espesor del bobinado.

Para $N$ vueltas con el mismo flujo enlazado, Faraday–Lenz da

$$
\mathcal E=-N\frac{d\Phi_B}{dt}
=-N\frac{d\Phi_B}{dx}v(t).
$$

El signo representa la oposición al cambio de flujo. El número $N$ del simulador corresponde a la captadora móvil, no a las bobinas grandes.

### 4.3. Circuito y magnitud medida

El modelo representa la captadora como una fuente de fem en serie con su resistencia propia:

$$
R_{\mathrm{ef}}=R_{\mathrm{carga}}\parallel R_{\mathrm{entrada}},
\qquad i=\frac{\mathcal E}{R_{\mathrm{propia}}+R_{\mathrm{ef}}},
\qquad V=iR_{\mathrm{ef}}.
$$

- **R propia:** resistencia del alambre de la captadora y sus conexiones.
- **R carga:** resistencia externa entre sus terminales.
- **R entrada:** resistencia presentada por el instrumento y la sonda.

En conexión directa, sin carga externa, se debe usar $R_{\mathrm{ef}}=R_{\mathrm{entrada}}$. Con entrada mucho mayor que la resistencia propia, el voltaje terminal se aproxima a la fem. Si se usa una resistencia externa conocida, la corriente por ella es $V/R_{\mathrm{carga}}$; la corriente total de la captadora incluye además la rama del instrumento.

La web todavía exige R carga positiva: **falta una opción explícita sin resistencia externa**. Introducir 1 MΩ como carga para representar solamente el osciloscopio duplica esa rama: junto al 1 MΩ ya incluido produce 0,5 MΩ efectivos.

### 4.4. Dependencia con velocidad e inclinación

Para el mismo perfil espacial de flujo, la fem en cada posición es proporcional a la velocidad. Con trayectoria, geometría y resistencias constantes, el modelo ideal desde reposo predice una amplitud proporcional a $\sqrt{\sin\theta}$. El marco original lo expresa como $I_{\max}\propto\sqrt{\sin\theta}$; una señal bipolar exige precisar qué pico o amplitud se compara. La predicción también puede contrastarse con voltaje si el circuito permanece fijo.

Mayor velocidad produce pulsos más altos y breves. Si se multiplica uniformemente la velocidad por dos en un tramo, la fem ideal duplica su altura y reduce su duración a la mitad. Para extremos de flujo fijados:

$$
\int_{t_1}^{t_2}\mathcal E\,dt=-N(\Phi_2-\Phi_1).
$$

Las áreas con signo se compensan al volver al mismo flujo. Esta igualdad corresponde a la fem; el voltaje medido depende del circuito.

La espira genera fem mientras cambia el flujo; no tiene una capacidad de almacenamiento de voltaje. Puede almacenar energía magnética $U=\tfrac12 L_{\mathrm{ind}}i^2$ si circula corriente. La autoinducción no está incluida en el modelo actual, que tampoco impone un máximo intrínseco de voltaje. El montaje real tiene límites de aislamiento, calentamiento y respuesta eléctrica.

### 4.5. Variables y límites

La variable independiente es $\theta$. Los observables posibles son $V(t;\theta)$, amplitud pico, pico a pico, duración del pulso o corriente inferida mediante un circuito especificado.

Mantener controlados: distancia de liberación, masa y configuración del carrito, condición inicial, posición de las bobinas, trayectoria, orientación y dimensiones de la captadora, vueltas, resistencias, excitación de las bobinas y configuración del osciloscopio.

La simulación omite rozamiento, inercia de ruedas, fuerzas de cables, frenado magnético, autoinducción, capacitancia y ruido. Para comparación cuantitativa hacen falta geometría real, campo caracterizado, velocidad e incertidumbres de las mediciones. La cuadratura fija puede requerir refinamiento en geometrías extremas: las verificaciones cubren los casos probados, no todas las combinaciones permitidas.

### 4.6. Comparación física y de ajustes del informe ampliado

**Antecedente histórico (29-11):** esta sección conserva cálculos de versiones
anteriores. Sus métricas y modelos no son el criterio vigente del informe final.
Consultar la sección 4.7 antes de realizar nuevos análisis.

El campo central se calcula con

$$
B_{0,H}=\left(\frac45\right)^{3/2}\frac{\mu_0N_HI_H}{R_H},
$$

con $N_H$ vueltas **por bobina**: la contribución de ambas ya está incluida.
La fuente verificada es el [manual IE4 de la Universidad de Basilea](https://ap.physik.unibas.ch/PDF/Manuals/English/IE4en.pdf),
apéndice A.1, pp. 7–8 impresas (páginas 8–9 del PDF). La extensión del campo
al recorrido transversal se deduce de Biot–Savart y se integra sobre la
captadora circular; no se sustituye el avance del carro en la fórmula axial.
La fem se calcula con $\mathcal E=-N(d\Phi_B/ds)v$ y se aplica un RC ideal.

La variante con pérdidas usa

$$
\frac{dv}{dt}=g(\sin\theta-\mu_{\mathrm{ef}}\cos\theta)-\gamma v,
\qquad \gamma=b/m.
$$

Se consultaron, sin modificarlos, el informe y los datos de
`../../lab 2/`, correspondientes al mismo carrito y riel. El análisis conserva
una copia de los siete tiempos medios en
[analisis/datos_lab2_tiempos.txt](../../analisis/datos_lab2_tiempos.txt).
[modelo_mecanico.py](../../analisis/modelo_mecanico.py) ajusta los tiempos con
$g=9,81\ \mathrm{m/s^2}$, escala temporal 0,30 s y angular 0,5°; las dos
distancias a 5° comparten un ángulo auxiliar. No se usan los voltajes de
inducción para estimar las pérdidas.

La variante conjunta da aproximadamente $\mu_{\mathrm{ef}}=0,00120$ y
$\gamma=0,295\ \mathrm{s^{-1}}$, con errores formales grandes (0,0238 y
1,06 s⁻¹). No identifica con precisión ambos mecanismos ni atribuye el término
viscoso exclusivamente al aire. Se supone que las pérdidas por unidad de masa
se transfieren al carrito equipado; de 10° a 15° se extrapola el rango del
laboratorio 2. El desarrollo se conserva en el análisis y la guía, pero
**se retiró del informe la sección de calibración con el laboratorio 2**, por
petición del usuario.

El gráfico físico final muestra solo **sin rozamiento** y **con rozamiento**;
esta última etiqueta incluye el término efectivo y el viscoso. Se retiraron
la tercera variante intermedia y la banda de campo para simplificar la figura.
La comparación histórica (29-11, no vigente) de las magnitudes medias da RMSE **0,753 mV sin
rozamiento** y **0,405 mV con pérdidas**, una reducción aproximada del 46 %.
Son discrepancias del modelo, no una medición independiente de fricción o aire.

Los tres ajustes empíricos usan los mismos once promedios, con igual peso:

| Modelo | RMSE (mV) | MAE (mV) | Residuo absoluto máximo (mV) | RMSE de validación (mV) |
| --- | ---: | ---: | ---: | ---: |
| $A\sqrt{\sin\theta}$ | 0,250 | 0,233 | 0,388 | 0,275 |
| $A\sqrt{\sin\theta}+b$ | 0,173 | 0,142 | 0,321 | 0,208 |
| $m\theta+c$ | 0,172 | 0,152 | 0,290 | 0,212 |

La validación excluye un ángulo completo cada vez. El gráfico muestra
**residuos absolutos** $|M_i-f(\theta_i)|$, con **puntos sin líneas**:
círculos, cuadrados y triángulos, siguiendo la preferencia visual del usuario
por el gráfico de `main.tex`. No interpretar la similitud de los ajustes
empíricos como identificación de una ley física nueva.

### 4.7. Metodología del análisis al 01-12-2026 (ajuste ordinario; antecedente de la etapa 7)

#### Extracción y control de calidad

El programa `analisis/extraccion.py` lee los CSV con `np.genfromtxt`,
`delimiter=","`, `skip_header=1`, `skip_footer=1`, toma la columna 2
(`MATH1V`) y convierte V a mV multiplicando por 1000. La última fila
exportada carece de MATH1V. El programa original calcula extremos globales;
por tanto, **no usarlo para sobrescribir automáticamente los TXT corregidos**.

Se revisaron las 22 pasadas mediante una mediana móvil de 21 muestras para
localizar los centros de los pulsos y ventanas diagnósticas de ±75 ms.
Se compararon los extremos originales de cada ventana con los globales:
43 de 44 coinciden. Esta comprobación no utiliza voltajes suavizados como
resultados ni establece una nueva corrección de línea base.

En [10°, repetición 2](../../datos/grado%2010/Rep2%2010%20grados0.csv),
el máximo global de 12,942190 mV ocurre en −0,849 s, antes del valle
(−4,410859 mV a −0,638 s). También hay perturbaciones breves en −0,868,
−0,848 y −0,529 s. El monte principal alcanza 6,465995 mV en −0,339 s.
La primera repetición alcanza 6,468364 mV. El criterio de sustitución es
la asociación temporal con el pulso estudiado, no la concordancia con el ajuste.
No se elimina ninguna pasada ni se modifica el CSV.

Filas correctas (punto decimal y signo ASCII):

```text
# picos_positivos_directos.txt
6        6.060906     5.839622
10       6.468364     6.465995
# picos_negativos_directos.txt
6       -3.525977    -3.572403
10      -4.397851    -4.410859
```

Explicar esta corrección metodológica en el informe, preferentemente en
extracción de datos, con una figura breve de MATH1V a 10° (repetición 2)
que marque el máximo global y el máximo del monte. El origen de las
perturbaciones no se ha determinado; no atribuirlas a cables, imanes, filtros
o al instrumento sin evidencia. Mantener también la captura original de la
primera repetición de 10° como ejemplo del filtrado CH1/MATH1V.

#### Estadística e incertidumbres

Referencia: clase 3, Medidas estadísticas y su error, material del profesor.
Aplicar las fórmulas a los máximos y mínimos por separado, con $N=2$
repeticiones por ángulo. En esta sección $N$ es el número de repeticiones.

| Magnitud | Expresión | Implementación |
| --- | --- | --- |
| Promedio | $\overline V=\frac1N\sum_j V_j$ | `np.mean(V, axis=1)` |
| Varianza | $\sigma_V^2=\frac1N\sum_j(V_j-\overline V)^2$ | `np.var(V, axis=1)` |
| Desviación estándar | $\sigma_V=\sqrt{\sigma_V^2}$ | `np.std(V, axis=1)` |
| Error estándar del promedio | $\delta V_{\rm est}=\sigma_V/\sqrt N$ | `sigma / np.sqrt(2)` |
| Resolución nominal adoptada provisionalmente | $\delta V_{\rm res}=0,01\ \mathrm{mV}$ | `0.01` |
| Incertidumbre de voltaje adoptada | $\delta V=\max(\delta V_{\rm est},\delta V_{\rm res})$ | `np.maximum(dV_est, 0.01)` |
| Incertidumbre angular adoptada | $\delta\theta=0,5^\circ$ | `xerr=0.5` |
| Error estándar de los parámetros | $\delta a_j=\sqrt{C_{jj}}$ | `np.sqrt(np.diag(covarianza))` |

Seguir la convención de clase con denominador N (`ddof=0`), no cambiarla
silenciosamente a N−1. Con dos repeticiones la estimación estadística es limitada.
El valor de 0,01 mV es una contribución nominal de resolución propuesta por
el grupo tras una consulta previa; no equivale a la exactitud total del
RIGOL DHO804. No afirmar que se verificó esa especificación para MATH1V.
Consultar los manuales locales de `Manual del osciloscopio/` y las condiciones
de adquisición si se requiere justificarla mejor. Tomar el máximo de ambas
contribuciones es un criterio práctico provisional, no una propagación
completa ni una cota garantizada de incertidumbre total.

Usar `plt.errorbar(theta, V_prom, xerr=0.5, yerr=dV, fmt="o")` para
representar las incertidumbres. En las gráficas de magnitudes de los mínimos,
usar `np.abs(Vmin_prom)` con incertidumbres positivas, sin mezclar series.
Las barras no ponderan el ajuste.

#### Modelos y ajustes

Partiendo del reposo y despreciando pérdidas,
$v(x,\theta)=\sqrt{2gx\sin\theta}$. Por Faraday–Lenz,
$\mathcal E=-N_{\rm espira}(d\Phi_B/dx)v$. Si el perfil de flujo y la
respuesta de medición son comparables entre pasadas, la dependencia ideal
de las magnitudes de los extremos es proporcional a $\sqrt{\sin\theta}$.
Los dos extremos pueden tener coeficientes distintos.

| Modelo | Expresión | Interpretación |
| --- | --- | --- |
| 1 | $A\sqrt{\sin\theta}$ | Predicción física ideal. |
| 2 | $A\sqrt{\sin\theta}+b$ | Extensión empírica con intercepto; no identificar b con fricción ni con una causa única. |

Los ángulos se expresan en grados y se convierten a radianes con
`np.deg2rad(theta)` al evaluar el seno. Los parámetros $A$ y $b$ se expresan en mV.

Cada modelo se ajustó a los once promedios de cada serie, con cuatro ajustes en total. Se emplearon
mínimos cuadrados ordinarios mediante `curve_fit(modelo, theta, y)`, sin
`sigma` ni pesos manuales. Esto se eligió por simplicidad y por la escasa
cantidad de repeticiones; no supone que todas las incertidumbres sean iguales.
La matriz de covarianza C da errores estándar formales de parámetros,
escalados por la varianza residual bajo los supuestos del ajuste. No
equivalen a propagar las incertidumbres instrumentales ni la angular.

Residuos con signo: $r_i=y_i-f(\theta_i)$; representarlos como puntos sin unir
con referencia horizontal en cero. Usar
$S=\sum_i r_i^2$ en mV², siguiendo `Analisis_de_residuous.ipynb` de clases.
No usar RMSE, MAE ni validación cruzada en el análisis definitivo. Se comparan
los mismos once datos dentro de cada serie. Comparar patrones, magnitud de
residuos, número de parámetros y motivación física; una suma menor no demuestra
una ley física. El modelo 2 contiene al modelo 1 y añade flexibilidad.

#### Alcance del informe y código

- Mantener `main.tex`; incorporar de `main_ampliado.tex` los diagramas de
  conexión de bobinas y filtro RC, la aclaración de corriente total y por rama,
  y la estructura del apéndice. Mantener la foto real del montaje y la captura
  `datos/Rep1 10 grados0.png`.
- Conservar la cinemática, Faraday–Lenz, dependencia angular y fórmula central
  de Helmholtz. Mencionar rozamiento, fuerzas de cables y centrado como
  limitaciones, sin calibraciones de Lab 2, integrales elípticas ni simulación
  de viscosidad en el análisis principal.
- Añadir tablas de valores individuales (máximos y mínimos) y promedios con
  incertidumbres; actualizar cifras significativas, resumen y conclusiones.
- Generar dos figuras de análisis (una por modelo), con subgráficos de ajuste
  y residuos; distinguir máximos y magnitudes de mínimos, y usar escalas
  comparables. Generar además la figura de la anomalía de 10°.
- Construir `analisis/analisis_induccion.ipynb` progresivamente, por celdas
  sencillas. Usar NumPy, Matplotlib y SciPy (`curve_fit`), como en clases.
  Una vez verificado el código, añadir Markdown explicativo para los tres
  integrantes. El notebook será el documento de trabajo.
- Trasladar el código definitivo a `analisis/analisis_induccion.py` para
  reproducir los cuatro ajustes y las dos figuras de comparación e incluirlo en el apéndice de LaTeX
  mediante `\lstinputlisting`. Comentarios breves a modo de títulos; una página
  es una preferencia, no un límite. Se conservan las operaciones estadísticas
  explícitas, nombres descriptivos y ciclos sencillos; el detalle pedagógico, exportación de tablas y figura
  de la perturbación quedan en el notebook. No mantener dos métodos divergentes.
- Referencias prioritarias: [Clases/Lab 1](https://github.com/Dewscot/Clases/tree/main/Lab%201),
  PDF del profesor (clase 3 y mínimos cuadrados), notebooks de clases 12 y 14
  y `tareas y codigos/` (informes previos). `ajuste_apendice.py` y
  las versiones previas de `analisis_induccion.py` son referencias históricas,
  no se reutilizan sin adaptar datos, incertidumbres y residuos.

## 5. Simulador web

- [Versión publicada](https://induccion-espira-laboratorio.candycurl2.chatgpt.site): acceso privado según el registro del 01-11-2026; conserva la versión anterior. La adaptación circular del 03-11 está en los archivos locales y no se ha publicado. Disponibilidad del enlace no comprobada en esta sesión.
- [Abrir localmente](../../simulacion_web/dist/index.html): funciona sin instalación ni conexión. Alternativamente, desde `simulacion_web/`, ejecutar `python3 -m http.server 8000 --directory dist` y abrir `http://localhost:8000`.

Funciones documentadas:

- Animación Canvas, reproducción, pausa, reinicio, barra temporal y velocidad de reproducción.
- Vistas en perspectiva y desde arriba, con bobinas laterales.
- Controles de campo central, radio y separación de bobinas, vueltas y radio de la captadora circular, resistencias y sonda ×1/×10.
- Inclinación numérica de 0° a 60° sincronizada con el deslizador. Conserva los decimales escritos; el deslizador redondea a dos decimales. Restablecer devuelve 10°. La precisión de entrada no implica precisión experimental.
- Gráficas de señal, campo, flujo y posición; campo y flujo disponibles incluso a 0°.
- Vista Hameg con escalas ajustables y tensión al BNC, incluida la atenuación de sonda; indicadores de pico, pico a pico, rapidez al centro y divisiones a 1 mV/div.
- CSV en unidades SI con parámetros y advertencia de resultados simulados. Entradas inválidas bloquean reproducción y exportación.
- Cálculo en Web Worker, alternativa en hilo principal y tablas reutilizadas según geometría.

La captadora inicia con **50 vueltas y radio de 4 cm**, estimaciones aportadas por el usuario. **B₀ = 1 mT, R propia = 1 Ω y R carga = 1000 Ω siguen siendo ejemplos**, no parámetros medidos. El radio de la captadora es ajustable entre 0,1 y 40 cm; las vueltas admiten enteros positivos. Si cambia la captadora, medir también su resistencia propia.

Archivos principales: `simulacion_web/dist/index.html`, `style.css`, `physics.js` y `app.js`; contraste numérico en `simulacion_web/verificar_modelo.py`; configuración de publicación en `simulacion_web/.openai/hosting.json`.

## 6. Osciloscopio Hameg HM 203-7

### 6.1. Conexión

Usar como máximo un canal: **CH I**. Conectar punta al terminal A de la captadora y masa al B, o medir en paralelo con la carga si está instalada. La masa del osciloscopio está conectada a tierra de protección.

Según la imagen del panel revisada en la bitácora web, cada entrada indica **1 MΩ ∥ 25 pF**. La web modela únicamente la parte resistiva: 1 MΩ para entrada directa/×1 y aproximadamente 10 MΩ con sonda ×10, además de dividir por diez el voltaje al BNC. La impedancia real con sonda depende de ella.

Para señales pequeñas se propuso conexión directa o sonda ×1. La entrada alta toma poca corriente y reduce la caída en R propia. Un amperímetro en serie requiere, en cambio, baja resistencia interna.

### 6.2. Ajustes iniciales propuestos

| Control | Propuesta inicial |
| --- | --- |
| Canal | CH I; CH I/II sin pulsar. |
| DUAL, ADD, X-Y | Sin pulsar. |
| Acoplamiento de entrada | DC. |
| Sensibilidad | 5 mV/div; MAG ×5 de CH I solamente si hace falta, para 1 mV/div efectivo. |
| Cero vertical | Centrado, con espacio para ambas polaridades. |
| Altura buscada | Aproximadamente 4–6 divisiones totales, sin recortar la señal. |
| TIME/DIV exterior | 50 ms/div como comienzo; no confundir con 50 µs. |
| Ajuste fino temporal | Mando central al tope izquierdo en CAL, sin forzarlo. |
| Ajustes finos | Vertical y temporal en CAL. |
| X-MAG ×10 | Sin pulsar. |
| Disparo | Interno, fuente CH I, acoplamiento DC; EXT sin pulsar. |
| AT/NORM | AUTO sin pulsar para localizar la base; NORMAL pulsado para disparar con el pulso. |
| LEVEL y flanco | Nivel por encima del ruido y dentro del primer pulso; flanco según su polaridad. |

En NORMAL puede no verse traza sin disparo válido. Las escalas proceden de propuestas orientadas por simulación: ajustar sensibilidad, tiempo y disparo con una pasada real.

**Sensibilidad y unidades, aclaradas el 03-11:** el manual (página 3 del PDF,
«Datos técnicos») especifica 5 mV/div en la escala ordinaria más sensible y
1 mV/div con expansión vertical Y×5. Con conexión directa o sonda ×1, un pulso
de 3 mV ocuparía 3 divisiones a 1 mV/div, desde la línea base. Es un ejemplo,
no una medición. Los milivoltios expresan **voltaje**; la corriente se expresa
en amperios o miliamperios. La sensibilidad de escala no es un umbral garantizado
de detección: hay que medir el ruido y observar una pasada real.

### 6.3. Registro y referencias

El HM 203-7 es analógico y no guarda trazas. Se propuso grabar la pantalla en vídeo y repetir las pasadas. Primero registrar línea base y ruido con el mismo cableado y escalas.

- [Imagen del panel](../../panel_osciloscopio_HM203-7.png): esquema de ubicación extraído de la página 23 del manual; no representa los ajustes ya colocados ni contiene anotaciones añadidas.
- Manual local: [Hameg — HM203-7, Manual Esp.pdf](../referencias/Hameg%20-%20HM203-7%2C%20Manual%20Esp.pdf).
- Referencia externa consignada el 28-10: [instrucciones reproducidas en ManualsLib](https://www.manualslib.com/manual/3288230/Hameg-Hm-203-7.html?page=21). No se volvió a consultar durante esta consolidación.

## 7. Verificaciones del software

Antecedentes del **modelo rectangular del 01-11-2026**; no se repitieron para esta consolidación:

- Nueve pruebas del modelo Python lateral aprobadas.
- Contraste JavaScript–NumPy: ocho casos y 17 magnitudes, incluidas series completas; tolerancias `rtol=2e-8`, `atol=1e-11`.
- Casos de campo y ángulo nulos, cambios de geometría, vueltas, resistencias y sonda ×10.
- Cálculo en Node: aproximadamente 29 ms iniciales y 0,4 ms de media al cambiar inclinación con tablas disponibles; tiempos de esa prueba.
- Chromium: apertura local, Worker y alternativa compatible, animación, pausa, tiempo, vistas, gráficas, escalas, CSV, validación y móvil; sin errores JavaScript en las pruebas exitosas.
- Entrada exacta de ángulo: decimales, sincronización, entradas vacías o fuera de rango, extremos 0°/60°, reinicio y móvil.
- Publicación privada inicial y actualización posterior confirmadas por Sites en esa sesión.

El **modelo circular del 03-11** pasó seis casos con una referencia independiente de flujo y gradiente, además de comprobaciones físicas y de interfaz; el detalle está en el historial. El script actual `python3 simulacion_web/verificar_modelo.py` verifica la captadora circular y reemplaza el contraste rectangular anterior.

## 8. Pendientes de trabajo

### Plan vigente para la presentación del 02-12-2026

**Etapa 1 — Datos experimentales**
- [x] Extraer los 44 extremos y conservar ambas repeticiones.
- [x] Comprobar montes y valles de las 22 pasadas.
- [x] Definir el criterio de corrección y actualizar el máximo de 10° en el TXT (push verificado).
- [x] Registrar la corrección y las decisiones en esta bitácora.
- [x] Corregir formato decimal y signo de las dos filas de 6°; comprobar lectura finita de ambos TXT.

**Etapa 2 — Notebook: estadística**
- [x] Crear `analisis/analisis_induccion.ipynb` e importar NumPy, Matplotlib y SciPy.
- [x] Leer ambos TXT con `np.genfromtxt`; comprobar forma (11, 3), ángulos coincidentes, signos y valores finitos.
- [x] Separar series y repeticiones; calcular promedios, varianzas, desviaciones estándar y errores estándar.
- [x] Aplicar el criterio provisional de resolución y preparar barras de error verticales y horizontales.
- [x] Graficar los datos antes de ajustar; comprobar valores y unidades.

**Etapa 3 — Notebook: modelos físicos**
- [x] Deducir el modelo ideal y realizar los dos ajustes con `curve_fit`.
- [x] Calcular incertidumbres de parámetros y residuos con signo.
- [x] Ajustar el modelo con constante a las dos series.
- [x] Comparar los cuatro ajustes por patrones de residuos, suma cuadrática y significado físico.

**Etapa 4 — Resultados del análisis**
- [x] Generar tablas de mediciones, promedios e incertidumbres.
- [x] Generar dos figuras de ajustes y residuos y la figura explicativa de 10°.
- [x] Añadir Markdown pedagógico al notebook.
- [x] Trasladar el análisis verificado al script Python; verificar coincidencia de resultados.
- [x] Revisar legibilidad, cifras significativas y glosario de variables.
- [x] Incorporar y confirmar en Git la revisión de código y glosario (e4c9166).
- [ ] Registrar en Git la revisión local de dos modelos.

**Etapa 5 — Informe LaTeX**
- [x] Simplificar la teoría y conservar los diagramas eléctricos y fotografías acordados.
- [x] Actualizar el procedimiento de extracción, incertidumbres, tablas y figuras.
- [x] Explicar modelos, parámetros, residuos y limitaciones; actualizar resumen y conclusiones.
- [x] Incorporar el apéndice de Python con tamaño de letra legible; admitir más de una página si hace falta.

**Etapa 6 — Cierre**
- [ ] Archivar versiones antiguas de análisis, figuras y `main_ampliado.tex`, conservando dependencias y trabajo grupal.
- [x] Registrar en la bitácora la revisión de dos modelos.
- [ ] Actualizar el README y el glosario, que todavía describen la comparación anterior.
- [ ] Revisar enlaces después de organizar los archivos; revisar el archivo `df` antes de decidir qué hacer con él.
- [ ] Corregir `.gitignore` para `.latex-build/`; publicar el PDF final en `entregables/` en lugar de registrar archivos auxiliares.
- [ ] Ejecutar el análisis desde cero, compilar y revisar el PDF definitivo; preparar la exposición.
- [x] Registrar el avance de esta sesión y el siguiente paso concreto para el compañero.

**Etapa 7 — Correcciones posteriores a la evaluación (03-12-2026)**
- [x] Revisar los criterios de la pauta: modelo y datos, ajuste, residuos, errores de parámetros y predicciones.
- [x] Aplicar los cuatro ajustes ponderados con las incertidumbres sin redondear.
- [x] Recalcular parámetros, errores formales, residuos y suma ponderada; contrastar con el ajuste ordinario.
- [x] Extrapolar hasta 60° y explicitar sus límites.
- [x] Actualizar Python, tablas, figuras, informe, README y glosario; conservar notebook anterior.
- [x] Compilar y revisar PDF corregido.
- [ ] Incorporar el paquete a Git, revisión del grupo y reentrega.

Las tareas de nueva instrumentación, simulación web y calibración mecánica
no bloquean la entrega del miércoles. Quedan como antecedentes o posibles
mejoras futuras.

### Pendientes históricos de preparación y ampliación

- [x] Incorporar en el informe ampliado la fórmula central de Helmholtz y su referencia.
- [x] Añadir los diagramas de bobinas en paralelo y del RC con salida sobre el capacitor.
- [x] Comparar picos y residuos absolutos y las predicciones con/sin pérdidas.
- [x] Preparar el informe de presentación en tres páginas y la guía de justificación aparte.
- [ ] Confirmar vueltas, dimensiones, centro de cruce y orientación del montaje con mayor precisión.
- [ ] Verificar que 3,42 A corresponde al total de la fuente y confirmar las corrientes por rama.
- [ ] Cuantificar incertidumbres de campo, ángulo y voltaje; completar los campos de portada del informe.
- [ ] Medir la rapidez del carrito equipado de forma independiente y verificar el centrado para cada ángulo.
- [ ] Caracterizar resistencia propia e inductancia de la captadora, ruido y efecto del RC sobre las amplitudes. El RC está documentado, pero no hay aquí una comparación controlada con/sin filtro que cuantifique su mejora.
- [ ] Si se retoma la web, actualizar explícitamente sus parámetros y añadir conexión directa sin resistencia externa; no confundir sus ejemplos con el montaje del informe.
- [ ] La alternativa de bobina de galletera sigue sin adoptarse; caracterizarla solo si se retoma.

## 9. Registro de próximas mediciones

Copiar esta ficha por sesión; los campos vacíos no representan datos obtenidos:

| Dato | Registro |
| --- | --- |
| Fecha y responsables | |
| Objetivo de la sesión | |
| Captadora: tipo, orientación, vueltas, dimensiones y resistencia | |
| Bobinas: posición, dimensiones, separación y excitación | |
| Campo: medido o supuesto, método y unidades | |
| Ángulo e incertidumbre | |
| Posición de liberación y distancia de referencia | |
| Carga externa y conexión | |
| Sonda, V/div efectivo, tiempo/div, acoplamiento y disparo | |
| Ruido y línea base | |
| Repetición; pico positivo, negativo, pico a pico y duración | |
| Vídeo, fotografía o archivo de datos | |
| Observaciones, comparación y siguiente paso | |

## 10. Historial de avances y decisiones

**Nota de vigencia:** las entradas fechadas conservan las decisiones de cada
sesión, incluso cuando emplean la palabra «vigente». En caso de conflicto,
prevalecen las decisiones vigentes de la sección 4.7 y la última entrada.

### 28-10-2026 — Preparación del osciloscopio

Se propuso CH I, DC, 5 mV/div o 1 mV/div mediante MAG ×5 y 50 ms/div. Se guardó la imagen del panel y se sugirió registro en vídeo. Sin señal real aportada ni ajustes confirmados en el instrumento.

### 01-11-2026 — Simulación web y geometría lateral

Se adoptó el modelo lateral tras la aclaración del usuario sobre las bobinas. Se creó y publicó la interfaz web, luego se añadió entrada numérica exacta de inclinación. Se documentaron resistencias, entrada del osciloscopio y relación entre velocidad, fem y energía. Quedó pendiente la conexión directa sin carga externa.

### 01-11-2026 — Consolidación de la bitácora

Se leyeron y reunieron los tres documentos de origen en este archivo. Se aclaró la diferencia entre voltaje observado y corriente inferida, y entre geometría confirmada y supuestos. Se incorporó como pendiente la consulta del usuario sobre sustituir la espira por el inducido de una galletera para medir campo magnético; todavía no se ha evaluado ni adoptado esa modificación. Las futuras actualizaciones se concentrarán en esta bitácora.

### 01-11-2026 — Bobina fija de galletera y consulta externa

El usuario confirmó que dispone de la bobina fija de una galletera y desconoce su número de vueltas. Falta saber si conserva el núcleo de hierro, su geometría y sus conexiones. Se discutió distinguir detección y comparación de señales de la medición de campo en teslas; no se hicieron pruebas ni se adoptó el reemplazo. Se creó `consulta_chatgpt_bobina_galletera.md` (ahora dentro del respaldo histórico ZIP), un resumen autónomo del contexto, las alternativas y las preguntas para continuar la consulta en ChatGPT web.


### 03-11-2026 — Captadora provisional circular y adaptación de la web local

El usuario consiguió una captadora de aproximadamente 50 vueltas y 4 cm de
radio, y confirmó continuidad del alambre. La fotografía está en
[figuras/captadora provisional.jpeg](../../figuras/captadora%20provisional.jpeg).
Se observa un bobinado aproximadamente circular, algo deformado y sin núcleo
visible; la fotografía no verifica vueltas, dimensiones ni aislamiento entre
vueltas. No se ha informado un valor de resistencia propia ni una señal medida.

Se sustituyó la captadora rectangular de la **web local** por una circular.
Se añadieron radio medio ajustable, diámetro y área por vuelta; se actualizaron
la animación, el cálculo de flujo, los metadatos y nombre del CSV. El número de
vueltas sigue siendo editable y ahora inicia en 50; el radio inicia en 4 cm.
La versión Python de Simulación 2 conserva la geometría rectangular anterior.
Esta modificación no actualiza la versión alojada en Sites.

El modelo usa N vueltas coincidentes, rígidas y sin núcleo. El flujo integra
el campo sobre el disco encerrado por cada vuelta, aunque el centro del aro
esté vacío. La normal se mantiene transversal, como en la geometría lateral
anterior. El montaje real deberá respetar esa orientación para contrastarlo.

Verificaciones realizadas:

- Node/NumPy: seis geometrías, incluyendo radios de 0,1; 4; 8; 15 y 40 cm,
  y un caso con bobinas grandes de radio 2 cm y captadora de radio 1 cm.
- Referencia independiente por franjas cartesianas y Biot–Savart más fino:
  errores normalizados menores de 0,03 % en flujo y 0,5 % en gradiente espacial.
- Duplicar vueltas duplica la fem; se comprobó la dependencia ideal con el ángulo,
  señal nula para campo o ángulo nulos y rechazo de entradas inválidas.
- Chromium: controles de vueltas y radio, reproducción, vistas, gráficas, CSV,
  reinicio, tamaño móvil y alternativa sin Worker; sin errores JavaScript.

Estos resultados verifican el programa para los casos probados, no la validez
experimental del modelo. Quedan pendientes campo, resistencia, geometría real
y registros de pasadas. Las combinaciones extremas de captadora grande y
bobinas muy próximas pueden requerir refinamiento numérico.


### 03-11-2026 — Aclaraciones de uso y consolidación final

Se leyó la propuesta `main.pdf` y se identificó el objetivo de comparar el voltaje
pico con la inclinación y, si es posible, con la rapidez. Se explicó continuidad,
la conveniencia de conservar un aro compacto y el significado del área encerrada.
El usuario confirmó continuidad; quedan pendientes resistencia y caracterización.
Se revisaron los datos técnicos del Hameg y se aclaró la diferencia entre mV de
voltaje y mA de corriente, y entre sensibilidad vertical y detección de señal.

A petición del usuario se dejaron reunidos en esta bitácora los avances,
decisiones, supuestos, resultados simulados y pendientes. Las dos bitácoras
anteriores y la consulta de galletera se archivaron íntegramente en
`documentos/archivo/antecedentes_2026-11-03.zip`, verificando el contenido antes
de retirar los archivos sueltos. Se actualizaron los enlaces y el README.
No se añadieron datos experimentales ni se repitieron pruebas numéricas durante
esta organización documental.

La consulta histórica de galletera queda como alternativa sin ensayar: se
habían considerado bobinas de relé, electroválvula, transformador o estator,
o fabricar una bobina contando vueltas. Para la bobina fija disponible faltaban
núcleo, conexiones, geometría, vueltas, resistencia e inductancia. Detectar o
comparar pulsos no equivale a medir campo en teslas; esto último requiere
caracterización o calibración. Un núcleo de hierro modificaría el campo y la
respuesta y no está representado en el modelo actual. No se identificó la
captadora circular fotografiada como esa bobina de motor.


### 04-11-2026 — Señal débil, interferencias y propuesta de filtro pasabajos

**Observación comunicada por el usuario:** en el último laboratorio el voltaje
fue tan bajo que no pudo medirse claramente con el osciloscopio, debido a señales
parásitas atribuidas a los cables de la captadora y a fuentes externas. No se
aportaron valores de amplitud, fotografías, trazas ni frecuencia medida del ruido.
La descripción de señal útil del orden de Hz y ruido del orden de MHz es una
hipótesis de trabajo, no una caracterización espectral confirmada.

El profesor recomendó usar un capacitor como filtro. El usuario confirmó que
disponen de resistencias y capacitores variables; no indicó sus rangos ni los
valores utilizados. No se confirmó todavía el montaje o ensayo de un filtro.

**Recomendación discutida:** probar un filtro RC pasabajos, con una resistencia
en serie entre el terminal A de la captadora y CH I, y un capacitor entre la
entrada CH I y el terminal B, conectado a la masa de CH I. El osciloscopio mide
sobre el capacitor. Instalarlo cerca de la entrada, con conexiones cortas.
La frecuencia de corte aproximada es `fc = 1/(2πRC)`, suponiendo resistencia
propia de la captadora pequeña frente a R, entrada del instrumento mucho mayor
que R y efectos inductivos despreciables en la banda útil. El filtro atenúa
componentes rápidas; no amplifica la señal.

Valores propuestos para explorar, no componentes ya adoptados ni resultados:

| R | C | Corte aproximado |
| --- | --- | --- |
| 10 kΩ | 100 nF | 159 Hz |
| 10 kΩ | 330 nF | 48 Hz |
| 10 kΩ | 1 µF | 16 Hz |

Se propuso empezar con 10 kΩ y 100 nF y aumentar C gradualmente si hace falta.
Usar un capacitor no polarizado para la señal bipolar. Un capacitor solo en
paralelo también modifica la respuesta, pero el filtrado depende de la resistencia
e inductancia de la captadora y puede presentar resonancia; no se dimensionó
esa alternativa. La inductancia y capacitancia no están incluidas en el simulador
actual, por lo que este no predice todavía la señal con filtro.

**Aclaración sobre escalas:** los milivoltios determinan la elección de VOLTS/DIV,
no TIME/DIV. La escala temporal depende de la duración del pulso. Se reiteraron
como inicio 5 mV/div, o 1 mV/div efectivo con Y×5, acoplamiento DC y 50 ms/div,
ajustando el tiempo hasta observar el pulso completo. El usuario no confirmó
el TIME/DIV realmente usado.

**Comprobaciones propuestas:**

- Trenzar juntos los dos cables de salida y reducir las áreas de los lazos y
  las conexiones de masa para disminuir captación de interferencias.
- Registrar línea base con el carrito quieto y comparar pasadas con y sin filtro,
  manteniendo ángulo y posición de liberación.
- Comprobar que al aumentar C no disminuya apreciablemente el pico ni se ensanche
  el pulso. La frecuencia de repetición de las pasadas no determina por sí sola
  el ancho de banda necesario para conservar su forma.
- Revisar especialmente la mayor inclinación, donde el pulso esperado es más
  breve. Una atenuación distinta según el ángulo sesgaría la comparación de U_pk.
- Una vez elegido el filtro, mantener R y C constantes entre ángulos y registrar
  sus valores. Comparar alturas requiere repeticiones, pues puede variar la pasada.
- Verificar la frecuencia del ruido: el corte de 159 Hz atenúa poco una posible
  interferencia de red de 50 Hz. No se identificó todavía su contribución.

Referencias consultadas durante la conversación:
[Analog Devices, filtro pasabajos y frecuencia de corte](https://www.analog.com/en/resources/technical-articles/a-beginners-guide-to-filter-topologies.html)
y [Tektronix, captación de ruido y conexiones de sondas](https://www.tek.com/en/documents/whitepaper/abcs-probes-primer).

Queda pendiente medir la duración y amplitud del pulso, caracterizar el ruido,
conocer los rangos de componentes disponibles y ensayar el filtro. No se informó
una señal recuperada ni una mejora experimental confirmada.

### 04-11-2026 — Lecturas recomendadas y cierre de la sesión

Se recomendaron las siguientes lecturas, en este orden, para comprender el
filtro RC pasabajos antes de ensayarlo:

1. [Electrónica básica, unidad 3 — Universidad Abierta y a Distancia de México](https://dmd.unadmexico.mx/contenidos/DCEIT/BLOQUE2/TM/03/KELB/U3/descargables/KELB_U3_Contenido.pdf).
   En español; buscar «Filtro pasa bajo RC» dentro del PDF. Introducción al
   circuito y a las frecuencias que deja pasar.
2. [An Introduction to Electrical Filters — Analog Devices](https://wiki.analog.com/university/courses/engineering_discovery/lab_5).
   En inglés, con enfoque experimental: construcción y observación de filtros RC.
3. [A Beginner’s Guide to Filter Topologies — Analog Devices](https://www.analog.com/en/resources/technical-articles/a-beginners-guide-to-filter-topologies.html).
   Leer primero la introducción y el filtro pasabajos de un polo; dejar las
   configuraciones avanzadas para después.

Conceptos para orientar la lectura: reactancia capacitiva
`X_C = 1/(2πfC)`, salida tomada sobre el capacitor, constante de tiempo
`τ = RC`, frecuencia de corte `fc = 1/(2πRC)` y efecto del filtro sobre la
altura y duración de un pulso. La transición es gradual: interesa reducir el
ruido sin alterar apreciablemente el pico útil que se comparará entre ángulos.

El usuario dio por terminada la sesión por hoy. Las lecturas quedan recomendadas,
sin confirmación de haberlas realizado. Al retomar, siguen pendientes la
caracterización de señal y ruido y el ensayo del filtro descrito arriba; no se
registraron nuevas mediciones ni pruebas del montaje.


### 29-11-2026 — Informe ampliado, predicciones y preparación de presentación

Se revisaron la bitácora única, los dos README, el LEEME del análisis y las
dos bitácoras históricas incluidas en el ZIP de antecedentes. Se creó
`main_ampliado.tex` como copia de `main.tex` para trabajar sin modificar el
original. También se revisaron los archivos del laboratorio 2 para el modelo
mecánico del mismo carrito, sin editarlos.

**Correcciones de parámetros y decisiones:**

- Captadora: de la estimación provisional de 50 vueltas a aproximadamente
  **90 vueltas**, con radio 4 cm.
- Bobinas grandes: se exploraron primero 250 vueltas y 3,42 A por bobina;
  esas hipótesis fueron reemplazadas por aproximadamente **125 vueltas por
  bobina** y **1,71 A por rama**, suponiendo 3,42 A totales en paralelo.
- Campo experimental: el recuerdo de **1,2 mT fue corregido por el usuario**;
  se conserva aproximadamente **1 mT**, con el intervalo 1,00–1,05 mT.
- El esquema eléctrico muestra terminales de referencia invertidos en una
  bobina: positivo de fuente a $+_1$ y $-_2$, negativo a $-_1$ y $+_2$.
  Esto sigue siendo paralelo; los signos de terminal no son el potencial
  impuesto por la fuente. La orientación y el bobinado determinan la suma de campos.
- Se unificaron los picos en magnitudes medias absolutas y se sustituyeron
  los residuos unidos por líneas por valores absolutos representados solo
  como puntos. Los resultados finales figuran en la sección 4.6.

**Decisiones editoriales para la presentación:**

- Mantener solo la expresión final del campo central de Helmholtz y una
  explicación breve del modelo mecánico. Las derivaciones extensas quedan aparte.
- Retirar la sección de calibración con laboratorio 2 y su gráfica del informe;
  conservar únicamente la comparación de predicciones con y sin rozamiento.
- Quitar referencias conversacionales a versiones anteriores o a un «informe
  original», y abreviar lo que ya se observa en los gráficos.
- Suprimir la tabla de picos redundante; mantener los gráficos, los diagramas,
  la tabla de errores y las referencias.
- Corregir saltos forzados, columnas y ubicación de figuras. Se pasó de siete
  páginas con espacios vacíos a **tres páginas**, sin reducir el tamaño del texto.

**Archivos para retomar:**

- [Informe editable](../../main_ampliado.tex) y [PDF de presentación](../../entregables/main_ampliado.pdf).
- [Guía de justificación editable](../../justificacion_formulas.tex) y
  [PDF de la guía](../../justificacion_formulas.pdf): fuerzas, movimiento con pérdidas,
  reparto de corrientes, derivación de Helmholtz y del campo transversal,
  flujo/Faraday, RC y métricas de ajuste. Su contenido detallado es apoyo de
  estudio y no forma parte del informe de presentación.
- [Análisis ampliado](../../analisis/analisis_ampliado.py),
  [modelo mecánico](../../analisis/modelo_mecanico.py),
  [instrucciones](#instrucciones-del-análisis) y
  [parámetros mecánicos](../../analisis/calibracion_mecanica.json).
- [Picos absolutos promediados](../../analisis/picos_absolutos_promedios.txt),
  [errores de ajustes](../../analisis/comparacion_ajustes.csv),
  [errores de predicciones](../../analisis/comparacion_predicciones_mecanicas.csv)
  y [predicción de Helmholtz](../../analisis/prediccion_helmholtz.csv).
- [Gráfico comparativo](../../figuras/ajustes_ampliados.pdf) y
  [residuos absolutos](../../figuras/residuos_ampliados.pdf).
  `figuras/calibracion_mecanica.pdf` queda como apoyo del análisis y no se
  incluye en el informe.

**Verificación:** se contrastaron la solución mecánica analítica y sus tiempos
de llegada con integración numérica de la ecuación diferencial. El campo
transversal mediante integrales elípticas coincidió con Biot–Savart integrado
directamente en tres posiciones. Refinar la cuadratura y las mallas espacial y
temporal cambió los picos menos del 0,002 % en los casos comprobados. Se
compilaron el informe y la guía y se inspeccionaron las figuras; la versión
final del informe tiene tres páginas, sin referencias indefinidas ni
advertencias de contenido que exceda los márgenes en la compilación revisada.
Estas comprobaciones verifican el cálculo y la edición, no sustituyen una
validación experimental de pérdidas o de parámetros del aparato.

Además, se adaptaron los delimitadores matemáticos de los Markdown del proyecto
a `$...$` y `$$...$$` para Obsidian, preservando los bloques de código: cuatro
de los seis archivos revisados requirieron cambios.


### 29-11-2026 — Sustitución por archivos de picos directos

Por instrucción del usuario, el análisis ampliado pasa a usar
[positivos directos](../../analisis/picos_positivos_directos.txt) y
[negativos directos](../../analisis/picos_negativos_directos.txt), con tres columnas
(ángulo y dos repeticiones). Se mantienen los 44 valores y se promedian las
cuatro magnitudes por ángulo, sin mediana móvil ni nueva corrección de base.
Se usa 12° como figura en los TXT, sin sustituirlo por 12,5°. Se conserva el
pico positivo de 12,942190 mV a 10° (otra repetición: 6,468364 mV).

Esta entrada sustituye las métricas de inducción anteriores: RMSE
proporcional **0,622 mV**, con constante **0,474 mV**, recta **0,487 mV**.
La predicción sin rozamiento da **0,697 mV** y con pérdidas **1,018 mV**:
con esta entrada, añadir las pérdidas no mejora la concordancia. Los
parámetros del montaje y del modelo mecánico no se reajustan a los voltajes.
Se regeneran los gráficos, las tablas, los promedios y los documentos;
main.tex y los archivos de entrada permanecen intactos.


### 29-11-2026 — Exclusión del pico inconsistente y consolidación de instrucciones

Por indicación del usuario se excluye exclusivamente el pico positivo de
**12,942190 mV a 10°, repetición 2**, por inconsistencia entre repeticiones.
El dato permanece en el TXT de entrada; la exclusión está explícita en
`analisis_ampliado.py`. No se elimina la pasada ni su pico negativo.

Quedan **43 extremos**. El promedio por ángulo da igual peso a ambos lóbulos:
primero se promedian las repeticiones válidas de cada signo y después ambas
magnitudes medias. Así, a 10° se usa un positivo y dos negativos; no se cambia
el peso relativo de los lóbulos por la exclusión.

Métricas vigentes, que sustituyen a las de las entradas anteriores:

| Ajuste | RMSE (mV) | MAE (mV) | Máximo absoluto (mV) | CV (mV) |
| --- | ---: | ---: | ---: | ---: |
| Proporcional | 0,435 | 0,386 | 0,728 | 0,473 |
| Con constante | 0,189 | 0,153 | 0,339 | 0,224 |
| Recta | 0,189 | 0,163 | 0,321 | 0,228 |

La predicción física da RMSE **0,466 mV sin rozamiento** y **0,796 mV con
pérdidas**. No se recalibran las pérdidas para forzar la concordancia.

Se integró el contenido de `analisis/LEEME.txt` aquí y se retiró ese archivo
para reducir documentos duplicados. Se corrigieron sus enlaces. En `main.tex`
solo se actualizó la referencia a las instrucciones; su análisis se conserva.

### Instrucciones del análisis

**Vigentes desde el 01-12:** seguir la sección 4.7 y las decisiones más recientes del historial. Se requiere Python con NumPy, SciPy, Matplotlib y Jupyter para el notebook; cualquier entorno que disponga de estos paquetes es válido. Ejecutar las celdas del notebook desde `analisis/`, donde se encuentran los TXT. El script utiliza la ruta de su propio archivo para leer los datos y puede ejecutarse desde la raíz con `python analisis/analisis_induccion.py`. Las figuras se guardan en `figuras/`; la exportación de las tablas y la figura de la perturbación está en el notebook. Compilar el informe principal con LaTeX Workshop o `latexmk -pdf main.tex` desde la raíz.

#### Instrucciones históricas del informe ampliado (29-11; no vigentes)

Para reproducir el informe ampliado anterior, desde la raíz del proyecto
(requiere las entradas de esa versión; no sobrescribir las figuras definitivas):

```bash
python3 analisis/analisis_ampliado.py
latexmk -pdf -outdir=.latex-build/main_ampliado main_ampliado.tex
latexmk -pdf -outdir=.latex-build/justificacion_formulas justificacion_formulas.tex
```

El script lee los dos archivos `picos_*_directos.txt` de tres columnas, conserva
los 44 extremos y regenera gráficos, promedios, errores y tablas LaTeX.
Los ajustes empíricos usan ahora `curve_fit` de SciPy en
`analisis/ajuste_curvas.py`, siguiendo los cuadernos de la clase 14 en
`tareas y codigos/`. Se retiró la validación CV por petición del usuario.
Para ejecutar solo ese código y generar figuras independientes de ajustes y
residuos: `python3 analisis/ajuste_curvas.py` (NumPy, SciPy y Matplotlib).
La versión paso a paso incluida en el apéndice se ejecuta desde la raíz con
`python3 analisis/ajuste_apendice.py` (NumPy, SciPy y Matplotlib). Imprime parámetros,
errores estándar, RMSE, MAE y máximo absoluto; guarda
`figuras/ajustes_apendice.pdf` y `figuras/residuos_apendice.pdf`.
Los ángulos se usan tal como figuran en esos archivos, incluido 12°. El código
requiere NumPy, SciPy y Matplotlib. La guía explica las hipótesis del cálculo.
El PDF de presentación se conserva en `entregables/main_ampliado.pdf`;
la guía se conserva en `justificacion_formulas.pdf`. Al cambiar entradas,
revisar también los números y conclusiones escritos en los documentos.

<details>
<summary>Contenido íntegro del antiguo LEEME.txt como antecedente histórico</summary>

Las métricas y decisiones siguientes corresponden a etapas anteriores.
No usar estas instrucciones para el análisis vigente; consultar la sección 4.7.

```text
Análisis de inducción

Los archivos picos_positivos.txt y picos_negativos.txt tienen dos columnas:
ángulo en grados y pico de voltaje en milivoltios. Hay una fila por pasada.
Para 5° a 9° se usaron Rep1.1 y Rep2.1, tomadas después de recentrar el riel.
De 10° a 15° se usaron Rep1 y Rep2. Los picos negativos conservan su signo.

Extracción de los picos

Si necesitas regenerar los dos TXT a partir de los CSV del osciloscopio,
ejecuta este comando desde la raíz con NumPy y SciPy instalados.

    python analisis/extraer_picos.py

El script busca las pasadas dentro de datos/ y sus subcarpetas. Usa el ángulo
del nombre del CSV. Por ejemplo, grado 12 contiene las pasadas de 12,5°.
Si solo tienes datos.zip, extráelo en la raíz para recuperar la carpeta datos/.

Se convirtió la traza MATH1V a mV y se aplicó una mediana móvil de 21 muestras
(aproximadamente 21 ms). Una vez localizado el máximo, se buscó el mínimo entre
0,52 s y 0,15 s antes de ese máximo. La línea base fue la mediana de MATH1V
antes del mínimo menos 0,14 s y después del máximo más 0,14 s, combinando las
muestras de ambos tramos. Se restó esa línea base a los dos picos suavizados.

Ajuste de los picos

Para actualizar los gráficos, ejecuta este comando desde la raíz con NumPy,
SciPy y Matplotlib instalados.

    python analisis/analisis_induccion.py

El script lee los TXT con np.genfromtxt, promedia las pasadas por ángulo y
calcula tres ajustes con curve_fit. Muestra los parámetros y el RMSE en la
consola y actualiza figuras/ajustes.pdf y figuras/residuos.pdf. Las dos tablas
están escritas en main.tex. Si cambias los datos, revisa también las tablas,
el resumen y los valores mencionados en la discusión antes de recompilar.

Para el informe abre main.tex. En el repositorio, la receta LaTeX Workshop
ya configurada compila ese archivo al guardar. También puedes ejecutar
latexmk -pdf main.tex desde la raíz.

Informe ampliado

Ejecutar python analisis/analisis_ampliado.py para reproducir los gráficos
ajustes_ampliados.pdf, residuos_ampliados.pdf y calibracion_mecanica.pdf,
los CSV comparacion_ajustes.csv, prediccion_helmholtz.csv y
comparacion_predicciones_mecanicas.csv y las tablas LaTeX del informe.
Después compilar main_ampliado.tex. No cambia el informe main.tex ni sus figuras.

Se comparan los picos absolutos en una sola serie. Por ángulo se promedian
las cuatro magnitudes: los dos extremos de las dos pasadas. Los 44 picos
individuales quedan visibles en el gráfico; no se impone igualdad exacta entre
lóbulos. picos_absolutos_promedios.txt conserva los once promedios utilizados.
La predicción también promedia las magnitudes de ambos extremos. El gráfico
de residuos usa valores absolutos, puntos sin unir y marcadores o, s y ^.
Las métricas y la validación se calculan sobre los once promedios agrupados.

Campo: 125 vueltas por bobina, radio y separación de 20 cm. Corriente total
3,42 A, estimando 1,71 A por rama en paralelo con resistencias de 1 ohm.
Campo teórico 0,961 mT; campo experimental aproximado 1 mT, intervalo
consignado 1,00–1,05 mT. El gráfico compara únicamente las variantes sin y con rozamiento.
Captadora: aproximadamente 90 vueltas y radio 4 cm. Distancia al centro: 0,60 m.
El cálculo integra el campo sobre la captadora, aplica Faraday y un RC ideal
de 1 ms. No incluye inductancia ni la respuesta exacta del filtro digital.

modelo_mecanico.py calibra las resistencias con datos_lab2_tiempos.txt,
copia de los siete tiempos medios del mismo carrito del laboratorio 2.
Usa x0=20,5 cm, escala temporal 0,30 s y angular 0,5 grados; ajusta tiempos
con ángulos auxiliares, compartidos para ambas distancias a 5 grados.
Fija g=9,81 y restringe las resistencias a valores no negativos.
La ecuación es dv/dt=g(sen(theta)-mu*cos(theta))-gamma*v, con gamma=b/m.
No se calibra con los voltajes. Parámetros conjuntos: mu~0,00120 y
gamma~0,295 1/s, con errores formales grandes; no identifican aire por separado.
Se supone la transferencia al carro equipado; 10–15 grados extrapola lab. 2.
Los resultados quedan en calibracion_mecanica.json. En la comparación de
magnitudes medias absolutas, el RMSE baja de 0,753 mV en el ideal a
0,661 mV con rozamiento y 0,405 mV con ambos términos.

justificacion_formulas.tex y justificacion_formulas.pdf, en la raíz,
explican las expresiones y sus fuentes, incluida la deducción de Helmholtz.

El informe presenta solo la comparación gráfica sin/con rozamiento;
el desarrollo de calibración se conserva en la guía de justificación y
en el código de análisis, y no se incluye como sección del informe.

Actualización de entrada: picos directos

El análisis ampliado usa exclusivamente picos_positivos_directos.txt y
picos_negativos_directos.txt (tres columnas: ángulo, repetición 1 y 2).
Conserva el ángulo 12 tal como figura y el pico positivo de 12,942190 mV
a 10 grados. No remapea ángulos ni aplica suavizado o nueva línea base.
Estos resultados sustituyen las métricas anteriores del informe ampliado:
RMSE empíricos 0,622 / 0,474 / 0,487 mV (proporcional, constante, recta).
RMSE físicos: sin rozamiento 0,697 mV, con pérdidas 1,018 mV.
La curva con pérdidas deja de mejorar la concordancia con esta entrada.
```

</details>


### 29-11-2026 — Reincorporación del pico de 12,942190 mV

El usuario revocó la exclusión: **se incluye nuevamente el pico positivo de
12,942190 mV a 10°, repetición 2**. La entrada previa de exclusión queda
como antecedente reemplazado. El análisis vigente usa los **44 extremos**,
cuatro por ángulo, sin descartar observaciones; se mantienen los once
promedios de magnitudes absolutas con igual peso de ambos lóbulos.

Se elimina la exclusión del código y se regeneran figuras, promedios, tablas,
informe y guía. RMSE vigentes: proporcional **0,622 mV**, con constante
**0,474 mV**, recta **0,487 mV**. Predicción física: **0,697 mV sin
rozamiento** y **1,018 mV con pérdidas**. Las instrucciones vigentes deben
leerse con esta corrección: no se aplica ninguna exclusión de picos.
`LEEME.txt` sigue integrado en esta bitácora y no se recrea.


### 29-11-2026 — Organización de los documentos Markdown

Se eligió mantener los temas en archivos separados dentro de
`documentos/markdown/`, en lugar de fusionar todos sus textos en un archivo
muy extenso. Esta bitácora funciona como índice y registro de decisiones;
las instrucciones de proyecto, simulación web, simulación anterior y marco
teórico inicial se conservan como documentos de consulta. Los dos README
se renombraron para distinguirlos. Se adaptaron los enlaces relativos y las
referencias desde LaTeX. El contenido del antiguo LEEME sigue integrado aquí.

Al revisar enlaces se verificaron 39 destinos locales existentes. Estas
referencias apuntan a archivos ausentes en el proyecto al organizarlo; se
conservan como antecedentes y no se han recreado:

- `../../Simulacion 2/SIMULACION_HELMHOLTZ.md`
- `../../Simulacion 2/simulacion_induccion_helmholtz.py`
- `../../analisis/picos_negativos.txt`
- `../../analisis/picos_positivos.txt`
- `../../panel_osciloscopio_HM203-7.png`
- `../../simulacion_induccion.py`
- `../archivo/antecedentes_2026-11-03.zip`
- `../borradores/marco teorico julio.pdf`
- `../referencias/Hameg - HM203-7, Manual Esp.pdf`


### 29-11-2026 — Enumeración de fotografías

Se renombraron las 43 fotografías de `Fotos/` con nombres consecutivos
`foto_001.jpeg`, `foto_002.jpeg`, etc., ordenadas por la fecha y hora de sus
nombres originales. La correspondencia y las huellas SHA-256 se conservan en
[nombres originales](../../Fotos/nombres_originales.csv). Se comprobó que
el contenido de cada imagen permanece idéntico tras el cambio de nombre.


### 29-11-2026 — Captura experimental en la figura 4

Se reemplazó la traza reconstruida de la figura 4 del informe ampliado por
[Rep1 10 grados0.png](../../datos/Rep1%2010%20grados0.png), captura del
RIGOL DHO804 con CH1 a la izquierda y el filtrado digital a la derecha.
Se actualizó la leyenda sin modificar los datos del análisis.

### 29-11-2026 — Código de ajuste basado en las tareas

Se creó [ajuste_curvas.py](../../analisis/ajuste_curvas.py), con lectura de los
dos TXT directos, promedio de las cuatro magnitudes por ángulo, conversión
a radianes y tres ajustes mediante fórmulas explícitas de mínimos cuadrados.
Se tomaron como referencia los códigos del resorte y del plano inclinado
en `tareas y codigos/`. El modelo sin constante usa la fórmula de una recta
forzada al origen. Los errores de parámetros se estiman a partir de los
residuos; no son incertidumbres instrumentales.

`analisis_ampliado.py` reutiliza la función de ajuste para las figuras, la
tabla de errores y la validación por ángulo de `main_ampliado.tex`.
Se comprobaron parámetros, errores formales y los 33 ajustes de validación
contra `curve_fit`: coinciden numéricamente. Se conservan los 44 extremos y
los RMSE vigentes de 0,622 / 0,474 / 0,487 mV.

### 29-11-2026 — Apéndice con código paso a paso

Por petición del usuario se añadió al final de `main_ampliado.tex` un apéndice
con el código completo de [ajuste_apendice.py](../../analisis/ajuste_apendice.py).
Se basa en las fórmulas explícitas de `Informe_Lab2_Lab_1.py` y
`Código_para_Informe_Lab_1.py`, y en la definición de residuos de la clase 12,
todos en `tareas y codigos/`. Los tres ajustes se escriben por separado,
sin funciones auxiliares, con comentarios y bucles sencillos para métricas
y validación por ángulo. Incluye errores estándar de parámetros, RMSE, MAE,
residuo absoluto máximo, CV y gráficos de ajustes y residuos absolutos.

Se ejecutó el programa y se verificó numéricamente la coincidencia de todos
los parámetros, sus errores y las cuatro métricas con el análisis vigente.
Se mantienen los 44 extremos, incluido 12,942190 mV a 10°.
El PDF actualizado en `entregables/main_ampliado.pdf` tiene seis páginas:
tres de informe y tres de apéndice a una columna. Se compiló sin referencias
indefinidas ni avisos de contenido fuera de márgenes y se inspeccionaron
visualmente las páginas del apéndice.


### 29-11-2026 — Retirada de CV y ajustes con curve_fit comentados

Por petición del usuario se eliminó la validación CV del código del apéndice,
del análisis ampliado, del CSV y de la tabla y el texto del informe.
Permanecen RMSE, MAE y residuo absoluto máximo, junto con los errores estándar
de los parámetros.

Se cambió el ajuste a `curve_fit` de SciPy en el código compartido y en
`ajuste_apendice.py`, siguiendo los cuadernos de la clase 14. El apéndice
presenta las tres funciones y sus ajustes por separado, con comentarios
sobre lectura, unidades, covarianza, residuos, métricas y gráficos. Los
modelos con seno reciben radianes y la recta usa grados. Los errores de
parámetros se obtienen como raíz de la diagonal de la covarianza, sin
ponderación instrumental. La transformación lineal anterior era válida;
el cambio se hace para seguir el método solicitado por el usuario.

Se ejecutaron ambos códigos y se contrastaron los parámetros y errores con
las fórmulas explícitas anteriores: coinciden dentro de la precisión numérica.
Los tres RMSE redondeados se mantienen en 0,622 / 0,474 / 0,487 mV.
Se conservaron todos los datos y se regeneraron los resultados del informe.
Las entradas anteriores sobre CV y fórmulas explícitas son antecedentes
sustituidos por esta decisión.

El PDF final tiene cinco páginas (tres de informe y dos de apéndice).
Se recompiló sin referencias indefinidas ni contenido fuera de márgenes,
se inspeccionaron las dos páginas de código y se actualizó el entregable.

### 29-11-2026 — Cierre y archivos para retomar

A petición del usuario queda guardado el estado final de esta sesión:
apéndice de código comentado, ajustes con `curve_fit` y validación CV retirada.
Para continuar, usar estos archivos:

- [Informe editable](../../main_ampliado.tex) y
  [PDF actualizado de cinco páginas](../../entregables/main_ampliado.pdf).
- [Código comentado incluido en el apéndice](../../analisis/ajuste_apendice.py):
  ejecutar desde la raíz `python3 analisis/ajuste_apendice.py`.
- [Código compartido de ajustes](../../analisis/ajuste_curvas.py) y
  [generador del análisis ampliado](../../analisis/analisis_ampliado.py),
  ambos actualizados al criterio vigente.

Se mantienen los 44 extremos y los once promedios. El informe y su tabla
conservan RMSE, MAE y máximo absoluto; los errores estándar de los parámetros
se calculan a partir de la covarianza de `curve_fit`. No hubo nuevas mediciones.

### 30-11-2026 — Consolidación del análisis definitivo y traspaso entre integrantes

Se acordó continuar el trabajo con un notebook progresivo y conservar `main.tex`
como documento principal, aprovechando selectivamente las mejoras del informe
ampliado. Esta decisión reemplaza la de usar `main_ampliado.tex` como informe
final. El código del apéndice se derivará del notebook una vez completado;
se buscará una página con comentarios cortos. Se mantienen ambos diagramas,
la fotografía del montaje y la captura original de 10°.

Se verificó el máximo anómalo de 10° y se acordó sustituir únicamente el valor
derivado del TXT por 6,465995 mV (máximo del monte), manteniendo intacto el
registro original y la medición negativa. Se comprobaron las otras 21 pasadas
con el diagnóstico descrito en la sección 4.7. El usuario confirmó la
exportación Screen tras STOP. Se conserva el antecedente de 12,5° reales
para el ángulo nominal de 12°.

Se consultó el commit [b05aaca](https://github.com/Dewscot/Laboratorio-I-Induccion/commit/b05aaca2fae297b1d3a0acbcc9cbe85aa50f6850).
El push contiene la corrección de 10°. También se detectó que en la segunda
repetición de 6° aparecen `5,839622` y `−3,572403` en los TXT; deben escribirse
`5.839622` y `-3.572403` antes de leer con NumPy. La corrección de ese formato
queda pendiente y no se ha hecho desde ChatGPT.

Se acordaron dos series separadas, incertidumbres según la clase 3,
barras de error angulares y de voltaje, tres modelos por serie con mínimos
cuadrados ordinarios, errores estándar de parámetros y residuos con signo.
Las predicciones con fricción/viscosidad, el promedio conjunto de magnitudes
y los resultados anteriores quedan como antecedentes, no como resultados
del informe definitivo. La sección 4.7 contiene el formulario y las razones
de estas decisiones; la sección 8 contiene la lista de trabajo vigente.

**Estado al cierre de aquella actualización (histórico):** extracción científicamente revisada; falta
normalizar el formato de 6° y comenzar el notebook de estadística. Aún no se
han ejecutado los nuevos ajustes, generado nuevas figuras, modificado LaTeX
ni hecho la limpieza del repositorio. No hubo nuevas mediciones de laboratorio.
Esta actualización modifica solo la bitácora entregada al usuario; no realiza
commits en GitHub. Al cerrar la próxima sesión, añadir una entrada fechada
con los archivos efectivamente modificados, pruebas, resultados y pendientes.


### 30-11-2026 — Cierre de estadística, modelos y preparación de resultados definitivos

**Prioridad:** esta entrada y las secciones vigentes 2, 4.7 y 8 prevalecen
sobre instrucciones antiguas, incluidas las del 29-11 y cualquier referencia
histórica a RMSE o al promedio conjunto de las cuatro magnitudes.

**Base verificada:** [commit 9edece9](https://github.com/Dewscot/Laboratorio-I-Induccion/commit/9edece9f5d63209a11d2940803ea7e733a39e82f).
Ambos TXT tienen 11 filas y tres columnas, valores finitos y ángulos
coincidentes. Se corrigió el formato de 6° y el máximo de 10° (repetición 2).
No se modifican CSV ni se realizan nuevas mediciones. Se conservan los mínimos
negativos en tablas y se ajustan sus magnitudes por separado de los máximos.

- Estadística según clase 3: promedio por fila (`axis=1`), varianza con N,
  desviación estándar `ddof=0`, error estándar $\sigma/\sqrt{2}$ y piso
  nominal de 0,01 mV mediante `np.maximum`. Las barras horizontales son ±0,5°.
  El piso no equivale a una caracterización completa de incertidumbre instrumental.
- Tres modelos: $A\sqrt{\sin\theta}$, $A\sqrt{\sin\theta}+b$ y $m\theta+c$.
  Usar grados en los datos, `deg2rad` en el seno; A, b, c en mV y m en mV/°.
  Ajustes ordinarios con `curve_fit` sin sigma; errores estándar de parámetros
  mediante la raíz de la diagonal de covarianza. Las barras no ponderan.
- **Cambio de métrica:** se sustituye RMSE por $S=\sum r_i^2$ (mV²), de
  acuerdo con `Analisis_de_residuous.ipynb` de clases. No usar MAE. Residuos
  con signo, referencia en cero; comparar modelos dentro de cada serie.
- El PDF independiente [Justificación de los tres modelos](../../.latex-build/justificacion_formulas/Justificacion_tres_modelos_induccion.pdf)
  contiene las deducciones. Los Markdown del notebook explican el código,
  funciones nuevas, decisiones y resultados, no reproducen la guía completa.

| Modelo | S máximos (mV²) | S magnitudes de mínimos (mV²) |
| --- | ---: | ---: |
| Proporcional | 5,4988 | 0,5104 |
| Con constante | 1,2455 | 0,2209 |
| Lineal | 1,2086 | 0,2672 |

| Modelo | Parámetro | Máximos | Magnitudes de mínimos |
| --- | --- | ---: | ---: |
| 1 | A (mV) | 15,9900 ± 0,5370 | 10,4066 ± 0,1636 |
| 2 | A (mV) | 6,8343 ± 1,6733 | 8,0181 ± 0,7047 |
| 2 | b (mV) | 3,8628 ± 0,6968 | 1,0077 ± 0,2934 |
| 3 | m (mV/°) | 0,1460 ± 0,0349 | 0,1687 ± 0,0164 |
| 3 | c (mV) | 5,2112 ± 0,3664 | 2,6157 ± 0,1723 |

El modelo proporcional presenta residuos de máximos positivos en 5°–9° y
negativos en 10°–15°. Los modelos 2 y 3 reducen la suma y ese patrón, aunque
quedan discrepancias (por ejemplo, a 7°). La recta obtiene la menor suma para
los máximos y el modelo con constante para las magnitudes de los mínimos.
No afirmar un ganador físico único, ni que Faraday-Lenz sea inválida. No
atribuir el intercepto a una causa específica; el centrado, ruido, fuerzas
resistivas y respuesta del circuito son posibles limitaciones no aisladas.

**Archivos preparados en etapa 4 (paquete para copiar a la raíz):**

- `analisis/analisis_induccion.ipynb`: reemplazar, con Markdown breve y salidas
  ejecutadas. Usa funciones comunes para no repetir dibujos; elimina la celda
  accidental `Error`. Genera tablas y cuatro figuras.
- `analisis/analisis_induccion.py`: reemplazar, 52 líneas, reproduce cálculos y
  tres figuras principales. Ejecutar `python analisis/analisis_induccion.py`
  desde la raíz; el objetivo de una página se comprobará en el informe.
- `figuras/modelo_1.pdf`, `modelo_2.pdf`, `modelo_3.pdf`: un panel de ajuste y
  otro de residuos, mismas escalas en los tres. Mostrar ambas series por colores
  y marcadores. `figuras/perturbacion_10_grados.pdf`: CSV original de la segunda
  pasada a 10°, marca 12,942 mV global y 6,466 mV en el monte a −0,339 s.
- `analisis/tabla_mediciones.tex`, `tabla_promedios.tex`, `tabla_parametros.tex`,
  `tabla_residuos.tex`: fragmentos `tabular` con `booktabs`, sin títulos ni
  etiquetas de tabla; usar `\input{analisis/...}` en el informe. Voltajes de
  mediciones en mV; seis decimales para trazabilidad, no exactitud. Redondeo de
  promedios y parámetros a la posición de la incertidumbre (dos cifras significativas).
- `documentos/markdown/BITACORA_UNICA.md`: esta actualización.

**Verificación:** se comprobaron las huellas Git de ambos TXT y del CSV de 10°,
se ejecutaron el notebook completo y el script con los mismos datos, y se
confirmaron las seis sumas y parámetros de la versión publicada. Se revisaron
visualmente los cuatro PDF. No se ha integrado ni compilado el informe final.

**Siguiente paso (etapa 5):** incorporar los archivos preparados y comprobar
los cambios con Git; trabajar sobre `main.tex`, no sobre `main_ampliado.tex`.
Integrar del ampliado los diagramas eléctricos, aclaraciones de Helmholtz y
corriente total/ramas, captura original `datos/Rep1 10 grados0.png` y apéndice.
Conservar foto del montaje; simplificar teoría retirando ajustes de rozamiento
/viscosidad, presentar tablas y nuevas figuras, explicar extracción de 10°,
incertidumbres, residuos, discusión, resumen y conclusiones. Revisar comentarios
anteriores de compañeros solo si quedan sin aplicar. Compilar y comprobar que
el apéndice sea legible, idealmente una página. Después archivar versiones
anteriores, actualizar README/bitácora, publicar PDF y preparar exposición.
No sobrescribir cambios grupales ni borrar archivos antes de comprobar dependencias.


### 01-12-2026 — Revisión final de etapa 4

Se verificó el commit [`a1fde45`](https://github.com/Dewscot/Laboratorio-I-Induccion/commit/a1fde45cfd83720cc4e3e5f211097c184655aa27): los once archivos de la etapa 4 están en sus rutas correctas. A petición del grupo, se aplican tres ajustes antes de editar `main.tex`:

- **Cifras significativas:** una cifra significativa en la incertidumbre (sin excepciones adoptadas), y redondeo de la magnitud a la misma posición decimal. Convención oral del profesor recordada por el grupo. Ejemplo: 5,7342575 ± 0,079162… mV → 5,73 ± 0,08 mV. Sustituye el criterio previo de dos cifras. Se conserva la precisión completa de los datos, cálculos, ajustes y barras de error. El notebook exporta así `tabla_promedios.tex` y `tabla_parametros.tex`; las tablas de mediciones individuales y sumas cuadráticas se mantienen.
- **Código:** se prioriza la claridad sobre la extensión. El script pasa de 52 a 70 líneas: mantiene varianza, desviación estándar y error estándar como operaciones separadas, funciones de modelo en varias líneas y nombres descriptivos (`parametros`, `covarianza`, `dparametros`, `voltaje_modelo`, `residuos`). Se conservan los ciclos para evitar repetir ajustes y figuras. Una página de apéndice no es un requisito.
- **Glosario:** [GLOSARIO_VARIABLES.md](GLOSARIO_VARIABLES.md) relaciona las variables Python con símbolos, significados y unidades; incluye la regla de redondeo y un enlace a la guía PDF de los tres modelos. Se enlaza también desde el notebook. El archivo `justificacion_formulas.tex` de la raíz corresponde al análisis ampliado histórico; no es la fuente de la guía PDF actual y no se modificó.

**Verificación:** notebook ejecutado completo y script ejecutado por separado. Los seis ajustes, sus incertidumbres y sumas cuadráticas coinciden con la versión anterior; los cuatro PDF son idénticos al renderizarlos. Se mantienen los TXT, CSV, `tabla_mediciones.tex` y `tabla_residuos.tex`.

**Archivos de reemplazo:** `analisis/analisis_induccion.ipynb`, `analisis/analisis_induccion.py`, `analisis/tabla_promedios.tex`, `analisis/tabla_parametros.tex`, `documentos/markdown/BITACORA_UNICA.md`; archivo nuevo `documentos/markdown/GLOSARIO_VARIABLES.md`. No se cambian las figuras ni `main.tex`. Próximo paso: incorporar esta revisión al repositorio y desarrollar la etapa 5 sobre `main.tex`, con `main_ampliado.tex` como referencia.


### 01-12-2026 — Etapa 5: integración del informe principal

Se comprobó el commit [`bd44429`](https://github.com/Dewscot/Laboratorio-I-Induccion/commit/bd44429b34b311a3fddc514e8800bdf5ddfa9c92): los seis archivos de la revisión de etapa 4 coinciden byte por byte con los preparados. Se ejecutó de nuevo `analisis/analisis_induccion.py` y se confirmaron los seis ajustes y sumas cuadráticas, sin modificar los datos. La preparación del informe se realiza sobre la estructura y portada de `main.tex`, usando `main_ampliado.tex` como referencia; no se modifica este último.

- Marco teórico: segunda ley de Newton, cinemática, Faraday–Lenz, tres modelos y su motivación; se retira el desarrollo cuantitativo de pérdidas mecánicas. Se mantiene la distinción entre el modelo ideal, el intercepto empírico y la aproximación lineal local.
- Montaje: incorpora los dos esquemas eléctricos del informe ampliado (bobinas en paralelo y RC), corriente total de 3,42 A y estimación de 1,71 A por rama; comparación aproximada del campo central teórico y experimental. Conserva la foto del montaje y la captura original del osciloscopio de la primera pasada a 10°.
- Método: exportación Screen tras STOP, señal MATH1V, extremos directos de los pulsos principales, corrección del máximo de la segunda pasada de 10° documentada con su figura. Se mantienen los CSV y las 22 pasadas. Ángulo nominal de 12° medido a 12,5°; incertidumbre angular adoptada de ±0,5°.
- Estadística: promedio, desviación estándar con denominador n, error estándar, piso nominal de 0,01 mV explícitamente provisional y no equivalente a la exactitud instrumental completa. Incertidumbres de una cifra significativa en tablas de promedios y parámetros, sin redondear cálculos.
- Resultados: incorpora mediante `\input` las cuatro tablas de `analisis/` y mediante `\includegraphics` las figuras de los tres modelos y la perturbación de 10°. Conserva ambas series por separado. Mínimos cuadrados ordinarios, residuos con signo, S en mV², incertidumbres de parámetros de la covarianza. Discusión y conclusiones actualizadas; no se declara un modelo físico ganador ni se atribuye el intercepto a una causa específica.
- Apéndice: incluye directamente `analisis/analisis_induccion.py` mediante `\lstinputlisting`, separado en dos páginas de código legible, sin reducir el tamaño de letra para forzar una sola página. Notebook y glosario siguen siendo material de consulta.

**Verificación:** `main.tex` compilado con `latexmk -pdf`, ocho páginas (seis de informe y dos de apéndice). Se revisaron visualmente las páginas renderizadas; la última compilación no presentó advertencias de referencias ni cajas desbordadas. No se realizaron cambios en GitHub. Se prepararon `main.tex`, un PDF de revisión y esta bitácora para incorporación manual. No se revisó nuevamente el PDF histórico de comentarios, ya que el grupo indicó que sus cambios estaban incorporados.

**Pendiente para etapa 6:** completar autores, docente, sección y fecha (marcadores conservados del original), revisar el contenido con el grupo, recompilar tras completar esos datos, ordenar archivos históricos sin romper rutas, actualizar README y decidir ubicación del PDF de entrega. Preparar la exposición. No borrar ni sustituir el análisis vigente ni regenerar figuras antiguas. No afirmar que el piso de resolución constituye una incertidumbre instrumental completa.

### 01-12-2026 — Revisión de la etapa 4: código y documentación

Base: commit `569ab6be2b600774c9a344dc5c1e915a69dc8da9`. Se prioriza la legibilidad sobre la longitud del apéndice. No cambiar datos, modelos, incertidumbres, cifras significativas ni el criterio de ajuste.

- Notebook: introducción neutral, sin entorno Conda personal ni referencia a un commit; lectura directa desde `analisis/` con `genfromtxt`; comprobaciones separadas; espacios y celdas por operación. Se recuperan los ajustes explícitos de cada modelo y serie, con covarianzas, predicciones, residuos y suma cuadrática identificables por nombre. No se ajusta dentro del ciclo gráfico.
- Visualización: código auxiliar después del análisis científico; listas de resultados ya calculados y ciclo sencillo que genera una figura por modelo, con comentarios sobre ambos paneles, curvas, residuos y formato. Se conservan escalas y apariencia. Exportación LaTeX al final del notebook; no interviene en los cálculos.
- Python del apéndice: 150 líneas, mismos cálculos explícitos y ciclo de visualización, sin validaciones ni exportación de tablas; mantiene `Path(__file__)` exclusivamente para una lectura robusta de los TXT. El glosario corresponde a las nuevas variables.
- Verificación: notebook ejecutado sin errores y script ejecutado por separado. Coinciden las seis sumas cuadráticas (5,4988/0,5104; 1,2455/0,2209; 1,2086/0,2672 mV²), parámetros e incertidumbres. Las cuatro tablas TeX son idénticas byte a byte y las cuatro figuras coinciden píxel a píxel al renderizar con los archivos anteriores. No hace falta reemplazarlas. El CSV usado para la figura de 10° coincide con el contenido de GitHub tras normalizar finales de línea.

Los CSV y TXT permanecen intactos. La revisión de presentación del informe se aplica después de incorporar este código; no reorganizar ni eliminar archivos históricos todavía.

### 01-12-2026 — Revisión de la etapa 5: composición del informe

Se mantiene `main.tex` como documento principal y `main_ampliado.tex` como referencia histórica. Se eliminan saltos forzados y cortes de columna innecesarios; el montaje y procedimiento fluyen en dos columnas. Se usa composición de ancho completo para las tablas por parejas (1–2 y 3–4) y los modelos, con descripciones breves junto a cada figura y discusión física posterior. No se cambian datos, ajustes ni los diagramas eléctricos. La introducción del apéndice se limita a una frase, sin referencias a archivos auxiliares ni instrucciones internas. El código de 150 líneas se incluye en tres páginas de tamaño legible.

Verificación: `latexmk -pdf` con los archivos revisados y las tablas/figuras reproducidas; nueve páginas (seis de informe y tres de apéndice), sin advertencias finales de referencias ni cajas desbordadas. Revisión visual de la composición: se mantienen algunos espacios al final de páginas para no partir tablas, figuras con su descripción o el apéndice; se evita el gran espacio dentro de las columnas de la versión anterior. Pendientes: completar datos administrativos, revisión por el grupo y organización/README de etapa 6. No se han modificado archivos directamente en GitHub.


### 01-12-2026 — Correcciones de cierre de las etapas 4 y 5 y traspaso al grupo

Se verificó el commit [`e4c9166`](https://github.com/Dewscot/Laboratorio-I-Induccion/commit/e4c9166e5385de654df20d4e8b80f646910580ce): las huellas Git de `main.tex`, notebook, script, glosario y bitácora coinciden exactamente con los archivos de la revisión entregada; el commit incluye también el PDF compilado.

- Se aplica `plt.style.use("bmh")` en el notebook y en el script, conforme a la recomendación del profesor transmitida por el grupo. Se regeneran las cuatro figuras; se conservan escalas, series, marcadores y resultados. Se retira el nombre interno MATH1V del título de la figura de 10°.
- En el informe se acortan pies de tablas 1–4, se amplía la separación horizontal entre las parejas y se añade separación vertical antes de Discusión. Se ajusta la distribución para aprovechar la página de tratamiento de datos. Las referencias y conclusiones quedan en la misma página; el PDF pasa de nueve a ocho páginas, cinco de contenido y tres de apéndice.
- Se simplifica el procedimiento: se describen las 22 pasadas analizadas sin enumerar los archivos descartados ni sus nombres internos. Se mantiene la información experimental sobre recentrado de 5° a 9°, el ángulo nominal de 12°, el filtrado digital, la extracción de extremos de los pulsos principales y la corrección de 10°. Los detalles informáticos y la trazabilidad permanecen en el notebook y esta bitácora.
- Se actualiza `README_PROYECTO.md` con rutas vigentes, modelos, procedimiento de ejecución y compilación. No hace falta ejecutar Python si las figuras/tablas correctas ya están guardadas: solo recompilar LaTeX. Para regenerar todos los resultados, ejecutar el notebook desde `analisis/`; el script genera solo las tres figuras de modelos y reproduce los ajustes.

Verificación local: script y notebook ejecutados; las sumas cuadráticas siguen siendo 5,4988/0,5104; 1,2455/0,2209; 1,2086/0,2672 mV². Las cuatro tablas siguen idénticas byte a byte. Compilación de `main.tex` con `latexmk`, sin referencias indefinidas ni cajas desbordadas. Se revisa visualmente la distribución de las páginas, en particular las tablas y discusión. No se modifican CSV, TXT ni criterios matemáticos.

**Siguiente paso para el grupo:** incorporar el paquete de cierre, completar los datos administrativos y recompilar/revisar la versión de entrega. Después, etapa 6: archivar análisis y figuras históricos, revisar el archivo `df`, actualizar enlaces y configuración de `.latex-build/`, conservar el PDF de la guía complementaria y publicar el informe definitivo en `entregables/`. Preparar la presentación oral. No se realizó ningún push desde ChatGPT.

### 01-12-2026 — Movimiento en la coordenada $x$ y comparación de dos modelos

Se retiró del informe la aproximación lineal $m\theta+c$. La comparación se centra en la dependencia que predice Faraday–Lenz y en el efecto de añadir una constante empírica. En el [informe](../../main.tex), $x$ mide la distancia recorrida sobre el riel desde el punto de liberación. Con esta convención, $v(x,\theta)=\sqrt{2gx\sin\theta}$ y $\mathcal E=-N(d\Phi_B/dx)v$.

Se revisaron el resumen, el marco teórico, el tratamiento de datos, las figuras, la discusión y las conclusiones. Se quitaron las filas del ajuste lineal de las [tablas de parámetros](../../analisis/tabla_parametros.tex) y de [sumas cuadráticas](../../analisis/tabla_residuos.tex). El [notebook](../../analisis/analisis_induccion.ipynb) y el [script](../../analisis/analisis_induccion.py) se actualizaron y ejecutaron con las mismas 22 pasadas. El apéndice A incluye las 129 líneas del script, repartidas entre estadística, ajustes y visualización.

| Modelo | $S$ de los máximos (mV²) | $S$ de las magnitudes de los mínimos (mV²) |
| --- | ---: | ---: |
| $A\sqrt{\sin\theta}$ | 5,4988 | 0,5104 |
| $A\sqrt{\sin\theta}+b$ | 1,2455 | 0,2209 |

El término constante reduce $S$ en ambas series dentro del intervalo de 5° a 15°. El ajuste tiene un parámetro adicional y el experimento deja abierta la causa física del desplazamiento.

Se recompiló [main.pdf](../../main.pdf) con `latexmk` y se comprobaron las referencias, las tablas y los cortes del código del apéndice. La revisión quedó en el árbol de trabajo local sobre el commit `f5499b6`. Quedan pendientes su incorporación a Git, la revisión con el grupo y la preparación de la exposición.

### 03-12-2026 — Etapa 7: ponderación y predicciones tras la evaluación

El usuario informó que la exposición del 02-12 fue satisfactoria. Los docentes permitieron corregir el informe para incluir predicciones (interpolación o extrapolación, según la pauta) y mínimos cuadrados ponderados. Se eligió extrapolar a 20° y 25° (sin nuevas mediciones), y conservar el modelo proporcional y el modelo con constante. La revisión parte del commit `dde7d18` verificado; no se realizó push desde ChatGPT.

Se conservó la estadística de clase con denominador N y el piso nominal de 0,01 mV; no se redondearon las incertidumbres para ponderar. Siguiendo `MMCP.ipynb` se usó `curve_fit(modelo, theta, y, sigma=dV, absolute_sigma=True)`. Los pesos son $1/(\delta V)^2$; sus razones máximo/mínimo son 438,4 en máximos y 508,8 en mínimos. La incertidumbre angular de 0,5° se representa, pero no se pondera directamente. Las incertidumbres de parámetros son formales, condicionadas a la validez de los pesos.

| Modelo | Serie | S ordinario anterior (mV²) | S tras ponderar (mV²) | χ² ponderado | χ² reducido |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | Máximos | 5,4988 | 7,0605 | 1895,97 | 189,60 |
| 1 | Mínimos (mag.) | 0,5104 | 0,5108 | 3168,87 | 316,89 |
| 2 | Máximos | 1,2455 | 2,2940 | 466,88 | 51,88 |
| 2 | Mínimos (mag.) | 0,2209 | 0,4205 | 806,50 | 89,61 |

El objetivo minimizado cambia de S a χ², por lo que S sin ponderar puede aumentar. Los valores reducidos muy superiores a 1 indican discrepancias respecto de las incertidumbres adoptadas: no justifican afirmar que los errores formales pequeños equivalgan a exactitud real. El modelo 2 reduce χ², sin demostrar una causa física. Se verificaron los parámetros mediante una solución independiente de mínimos cuadrados lineales en $u=\sqrt{\sin\theta}$.

Se añadieron la figura de extrapolación y la tabla de predicciones. La propagación a ángulo fijo usa $\sqrt{JCJ^T}$ con $J=(u)$ o $(u,1)$, conservando la covarianza entre A y b. No es un intervalo de predicción de una nueva medición y no incluye la incertidumbre angular ni la discrepancia del modelo. El informe incorpora estas advertencias y la nueva interpretación de residuos.

El script vigente imprime parámetros, errores, S, χ² y predicciones, y regenera las tres figuras analíticas. Los fragmentos TeX de parámetros, χ² y predicciones se prepararon a partir de estos resultados; las tablas de mediciones y promedios se verificaron idénticas byte por byte al repositorio. Los TXT reconstruidos para ejecutar la comprobación también coinciden en hash. El notebook se conserva como referencia ordinaria (no ejecutar para regenerar los archivos vigentes). La organización de archivos históricos queda pendiente, no bloquea la reentrega.

Se compiló `main.tex` con latexmk: nueve páginas (cinco de informe, cuatro de apéndice). Se revisaron gráficos, tablas, predicciones y discusión; sin referencias indefinidas ni cajas desbordadas. El paquete incluye el PDF corregido en `entregables/`. Pendiente revisión y publicación por el grupo.


### 03-12-2026 — Revisión de presentación de la etapa 7

Por acuerdo con el usuario, se mantiene el método ponderado y los cuatro ajustes sin cambios. La Tabla 4 presenta solo el chi cuadrado reducido (189,6/316,9 para el modelo 1; 51,9/89,6 para el modelo 2). La metodología describe los pesos y la covarianza matemáticamente; los argumentos específicos de SciPy quedan en el apéndice. Se explicita una sola vez en el tratamiento de datos que la incertidumbre angular se representa gráficamente y no se pondera.

La figura de extrapolación se extiende hasta 60°, con puntos y barras de error más discretos, sombreado y líneas discontinuas. Se elimina la tabla de predicciones y la propagación matricial de sus incertidumbres del informe y código. A 60° los máximos predichos son 14,04 y 11,59 mV, y las magnitudes de mínimos 9,67 y 7,44 mV (modelos 1 y 2 respectivamente). No se consideran mediciones ni se afirma que el montaje permita alcanzar dicho ángulo. La discusión se simplifica y evita repetir los valores tabulados.

Se ejecutó el script y se comprobaron los mismos parámetros y errores que en la primera revisión ponderada. Los TXT y las tablas de mediciones y promedios coinciden con los hashes del repositorio. Se compiló el informe (9 páginas) y revisó visualmente. No se modifica el notebook ni el glosario; no son parte de la entrega. La tabla de predicciones anterior deja de utilizarse. Pendiente revisión grupal, push y reentrega.
