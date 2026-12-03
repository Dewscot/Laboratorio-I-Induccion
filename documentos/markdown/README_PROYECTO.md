# Laboratorio I — Inducción electromagnética

Experimento de inducción mediante una espira móvil sobre un plano inclinado y bobinas de Helmholtz. Informe principal: [`main.tex`](../../main.tex). La presentación se realizó el miércoles 2 de diciembre de 2026.

## Estado actual — 03-12-2026

Exposición realizada el 2 de diciembre. La etapa 7 incorpora los dos puntos solicitados después de la evaluación: mínimos cuadrados ponderados y predicciones fuera del intervalo medido. Pendiente revisión grupal, push y reentrega.

- [Informe definitivo corregido](../../entregables/Informe_Induccion_etapa7.pdf) y [fuente LaTeX](../../main.tex).
- [Bitácora única de trabajo](BITACORA_UNICA.md): consultar criterio vigente y entrada del 03-12.
- [Python de análisis vigente](../../analisis/analisis_induccion.py).
- [Glosario de variables](GLOSARIO_VARIABLES.md): referencia de estudio, no actualizado en esta revisión.
- [Notebook anterior](../../analisis/analisis_induccion.ipynb): referencia del análisis ordinario de dos modelos; **no ejecutarlo para regenerar la entrega**, porque puede sobrescribir figuras y tablas vigentes.
- [Guía complementaria de los tres modelos](../../.latex-build/justificacion_formulas/Justificacion_tres_modelos_induccion.pdf): antecedente; el informe utiliza solo los modelos 1 y 2.

## Datos y análisis vigente

- [Máximos](../../analisis/picos_positivos_directos.txt) y [mínimos](../../analisis/picos_negativos_directos.txt): 11 ángulos de 5° a 15°, dos repeticiones por ángulo. No se modifican TXT ni CSV. La corrección de 10° está documentada en la bitácora.
- Promedio, varianza con denominador N, error estándar, piso nominal de 0,01 mV y 0,5° de incertidumbre angular. Se ajustan por separado máximos y magnitudes de mínimos.
- Dos modelos, A√sen θ y A√sen θ + b, cuatro ajustes ponderados con `sigma=dV`, `absolute_sigma=True`. Residuos con signo en mV, χ² adimensional (la Tabla 4 muestra únicamente χ² reducido) y errores formales obtenidos de la covarianza. La incertidumbre angular no interviene directamente en los pesos. χ² reducido es muy superior a uno; los errores formales no representan incertidumbre total.
- Extrapolación hasta 60°, con un ejemplo numérico en el texto; no se presentan incertidumbres de predicción. No son mediciones ni resultados validados fuera del intervalo experimental.

## Ejecutar y compilar

Se requiere Python con NumPy, SciPy y Matplotlib. Desde la raíz:

```bash
python analisis/analisis_induccion.py
```

El script imprime los parámetros, incertidumbres, χ² reducido y predicciones a 60°; regenera `figuras/modelo_1.pdf`, `figuras/modelo_2.pdf` y `figuras/extrapolacion.pdf`. Las tablas TeX de la entrega se prepararon a partir de estos resultados, no las genera automáticamente el script. Si cambian los datos, revisar también las tablas y el texto del informe. Las tablas de mediciones y promedios y la figura de perturbación de 10° permanecen sin cambios.

**Para revisar la entrega corregida basta abrir el PDF incluido o compilar `main.tex`**, puesto que todas las figuras y tablas requeridas están guardadas. No ejecutar el notebook anterior para compilar.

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

Revisión del PDF por el grupo, incorporar el paquete de etapa 7 a Git y reentregar. Archivar versiones anteriores y revisar enlaces/configuración de compilaciones después de la reentrega; no eliminar antecedentes ni datos originales.
