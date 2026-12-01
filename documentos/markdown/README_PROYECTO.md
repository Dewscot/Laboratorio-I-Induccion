# Laboratorio I — Inducción electromagnética

Experimento de inducción mediante una espira móvil sobre un plano inclinado y bobinas de Helmholtz. Informe principal: [`main.tex`](../../main.tex). La presentación se realizará el miércoles 2 de diciembre de 2026.

## Estado actual

Las etapas 1 a 5 están desarrolladas: extracción y comprobación de datos, estadística experimental, ajustes, figuras y tablas, y redacción del informe. La revisión de cierre conserva los resultados y mejora la composición del PDF y la legibilidad del código. Quedan por completar los datos del grupo, revisar la versión de entrega y organizar los archivos históricos (etapa 6).

- [Bitácora única de trabajo](BITACORA_UNICA.md): decisiones vigentes, historia, verificaciones y pendientes. Consultar primero el estado vigente y la última entrada antes de hacer cambios.
- [Notebook de análisis](../../analisis/analisis_induccion.ipynb): desarrollo por celdas, explicaciones, resultados y exportación.
- [Glosario de variables](GLOSARIO_VARIABLES.md): relación entre variables de Python, símbolos y unidades.
- [Guía complementaria de los tres modelos](../../.latex-build/justificacion_formulas/Justificacion_tres_modelos_induccion.pdf): deducciones matemáticas. No confundir con el archivo `justificacion_formulas.tex` de la raíz, que pertenece al análisis ampliado histórico.

## Datos y análisis vigente

- [Máximos](../../analisis/picos_positivos_directos.txt) y [mínimos](../../analisis/picos_negativos_directos.txt): 11 ángulos nominales de 5° a 15°, dos repeticiones por ángulo, voltajes en mV. Se conservan los CSV originales. Los extremos corresponden a los pulsos principales; la corrección de 10° está documentada en la bitácora.
- Promedio por ángulo, varianza con denominador N, error estándar y límite nominal provisional de 0,01 mV. Se conservan ambas series por separado. Incertidumbre angular adoptada ±0,5°.
- Tres modelos mediante mínimos cuadrados ordinarios: A√sen θ, A√sen θ + b y mθ + c. Incertidumbres de parámetros a partir de la covarianza; comparación mediante residuos con signo y suma cuadrática, sin RMSE.
- Las tablas de promedios y parámetros emplean una cifra significativa en la incertidumbre; los cálculos conservan la precisión completa.

## Ejecutar el análisis y compilar el informe

Se requiere Python con NumPy, SciPy y Matplotlib; Jupyter para el notebook. No se exige un entorno Conda específico.

**Para ver el informe actualizado, basta compilar `main.tex` si las figuras y tablas ya están generadas.** LaTeX incorpora los PDF, fragmentos de tablas y el listado Python que estén guardados en el repositorio; no ejecuta automáticamente el análisis.

Si cambian los datos o el análisis, ejecutar todas las celdas de [`analisis_induccion.ipynb`](../../analisis/analisis_induccion.ipynb) desde la carpeta `analisis/`. El notebook genera las cuatro tablas `analisis/tabla_*.tex` vigentes y las cuatro figuras: [modelo 1](../../figuras/modelo_1.pdf), [modelo 2](../../figuras/modelo_2.pdf), [modelo 3](../../figuras/modelo_3.pdf) y [perturbación de 10°](../../figuras/perturbacion_10_grados.pdf). Las gráficas usan el estilo `bmh` de Matplotlib, con escalas comparables.

El [script del apéndice](../../analisis/analisis_induccion.py) reproduce los seis ajustes y las tres figuras de comparación. Desde la raíz:

```bash
python analisis/analisis_induccion.py
```

El script no genera las tablas ni la figura de la perturbación: para ello se usa el notebook. Si cambian las mediciones, revisar también los valores y conclusiones escritos en `main.tex`.

### VS Code y LaTeX Workshop

Abrir la carpeta completa del repositorio. Se requiere una distribución LaTeX que incluya `latexmk` y la extensión LaTeX Workshop. Abrir `main.tex` y compilar al guardar o con la receta latexmk (PDF). La configuración del proyecto guarda el PDF en `.latex-build/main/main.pdf`.

### Terminal

Desde la raíz del repositorio:

```bash
latexmk -pdf -outdir=.latex-build/main main.tex
```

La carpeta `.latex-build/` contiene compilaciones y auxiliares; actualmente hay PDF publicados allí. En la etapa 6 se revisará la exclusión de auxiliares y se guardará el PDF de entrega en `entregables/`, sin romper enlaces a la guía de modelos. No eliminar archivos históricos todavía.

## Antecedentes y simulación (no son el análisis vigente)

`main_ampliado.tex` y los otros scripts de ajuste, simulación y pérdidas mecánicas se conservan como antecedentes. No regenerar el informe actual con esos programas ni sobrescribir las figuras vigentes.

- [Simulación web local](../../simulacion_web/dist/index.html), animación Canvas con bobinas a los costados del riel y campo de Biot–Savart. [Instrucciones y supuestos](README_SIMULACION_WEB.md).
- [Versión web publicada (acceso privado)](https://induccion-espira-laboratorio.candycurl2.chatgpt.site): versión anterior.
- [Simulación anterior en Matplotlib](SIMULACION.md): campo uniforme de bordes definidos, geometría distinta; se ejecuta con `python simulacion_induccion.py` si se desea consultar el antecedente.
- [Respaldo histórico](../archivo/antecedentes_2026-11-03.zip).

## Pendientes de cierre

Completar integrantes, docente, sección y fecha; revisión del PDF por el grupo; confirmar los cambios del último paquete; archivar versiones anteriores y corregir enlaces y configuración de compilaciones; preparar la exposición. El análisis científico no debe modificarse sin una justificación documentada.
