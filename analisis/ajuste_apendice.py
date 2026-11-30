# Ejecutar desde la raiz: python3 analisis/ajuste_apendice.py
import numpy as np  # Operaciones con arreglos y funciones matematicas.
import matplotlib.pyplot as plt  # Herramientas para dibujar graficos.
from scipy.optimize import curve_fit  # Ajuste por minimos cuadrados.
# 1. Leer los archivos: angulo, repeticion 1 y repeticion 2.
positivos = np.genfromtxt('analisis/picos_positivos_directos.txt')
negativos = np.genfromtxt('analisis/picos_negativos_directos.txt')
theta = positivos[:, 0]  # Columna 0: los once angulos en grados.
# Las columnas 1 y 2 contienen los picos de las dos pasadas.
# abs toma sus magnitudes; dividir por 4 da el promedio por angulo.
Y = (np.abs(positivos[:, 1]) + np.abs(positivos[:, 2])
     + np.abs(negativos[:, 1]) + np.abs(negativos[:, 2])) / 4
rads = theta * np.pi / 180  # Convertir a radianes para usar np.sin.
# 2. Definir las tres funciones que curve_fit debe ajustar.
# x es el angulo en radianes en las dos funciones con seno.
def proporcional(x, A):
    return A * np.sqrt(np.sin(x))  # A es el parametro a ajustar.

def con_constante(x, A, b):
    return A * np.sqrt(np.sin(x)) + b  # A y b son parametros libres.

# En la recta, x representa el angulo en grados.
def recta(x, m, c):
    return m * x + c  # m es la pendiente; c es el intercepto.

# 3. Ajustar cada modelo y obtener los errores de sus parametros.
# curve_fit entrega dos arreglos: parametros y matriz de covarianza.
# Sin sigma, todos los promedios tienen el mismo peso.
# La diagonal de la matriz contiene las varianzas de los parametros.
# Su raiz cuadrada da los errores estandar, como en la clase 14.
param1, matriz1 = curve_fit(proporcional, rads, Y)
A1 = param1[0]  # El unico parametro del modelo proporcional.
error_A1 = np.sqrt(matriz1[0, 0])  # Raiz de la unica varianza.
Y1 = proporcional(rads, A1)  # Predicciones en los angulos medidos.
res1 = Y - Y1  # Residuos con signo: dato menos prediccion.

param2, matriz2 = curve_fit(con_constante, rads, Y)
A2, b = param2  # Extraer los dos parametros, en el orden de la funcion.
error_A2, error_b = np.sqrt(np.diagonal(matriz2))
Y2 = con_constante(rads, A2, b)  # Predicciones del segundo modelo.
res2 = Y - Y2  # Diferencias respecto de los once promedios.

param3, matriz3 = curve_fit(recta, theta, Y)  # Aqui se usan grados.
m, c = param3  # Pendiente e intercepto de la recta.
error_m, error_c = np.sqrt(np.diagonal(matriz3))
Y3 = recta(theta, m, c)  # Predicciones de la recta.
res3 = Y - Y3  # Residuos de la recta.

# Mostrar cada parametro junto con su error estandar.
# A1, A2, b y c se expresan en mV; m se expresa en mV/grado.
print('Proporcional: A y error =', A1, error_A1)
print('Con constante: A y error =', A2, error_A2)
print('Con constante: b y error =', b, error_b)
print('Recta: m y error =', m, error_m)
print('Recta: c y error =', c, error_c)
# 4. Calcular las tres medidas de error de la tabla del informe.
nombres = ['Proporcional', 'Con constante', 'Recta']  # Etiquetas.
residuos = [res1, res2, res3]  # Un arreglo de residuos por modelo.
RMSE = np.zeros(3)  # Reservar un valor de RMSE para cada modelo.
MAE = np.zeros(3)  # Reservar un valor de MAE para cada modelo.
maximo = np.zeros(3)  # Reservar un error maximo para cada modelo.
for j in range(3):  # j recorre los modelos: 0, 1 y 2.
    res = residuos[j]  # Elegir los residuos del modelo actual.
    RMSE[j] = np.sqrt(np.mean(res**2))  # Raiz del error cuadratico medio.
    MAE[j] = np.mean(np.abs(res))  # Promedio de magnitudes de los residuos.
    maximo[j] = np.max(np.abs(res))  # Mayor diferencia absoluta.
    print(nombres[j], 'RMSE, MAE, maximo (mV):',
          RMSE[j], MAE[j], maximo[j])  # Mostrar los tres resultados.
# 5. Dibujar los datos y las tres curvas ajustadas.
h = np.linspace(np.min(theta), np.max(theta), 300)  # Angulos en grados.
h_rad = h * np.pi / 180  # Los mismos angulos, ahora en radianes.
plt.figure(figsize=(7, 4))  # Crear una figura de 7 por 4 pulgadas.
# Dibujar las cuatro magnitudes por angulo como puntos grises.
plt.scatter(theta, np.abs(positivos[:, 1]), color='gray',
            s=15, label='Picos individuales')  # Positivos: pasada 1.
plt.scatter(theta, np.abs(positivos[:, 2]), color='gray', s=15)
plt.scatter(theta, np.abs(negativos[:, 1]), color='gray', s=15)
plt.scatter(theta, np.abs(negativos[:, 2]), color='gray', s=15)
# Promedios negros sobre los otros puntos; zorder controla ese orden.
plt.scatter(theta, Y, color='black', label='Promedios', zorder=5)
plt.plot(h, proporcional(h_rad, A1), label='Proporcional')
plt.plot(h, con_constante(h_rad, A2, b), '--', label='Con constante')
plt.plot(h, recta(h, m, c), ':', label='Recta')  # Linea punteada.
plt.xlabel('Angulo (grados)')  # Nombre del eje horizontal.
plt.ylabel('Magnitud media (mV)')  # Nombre del eje vertical.
plt.grid(True)  # Agregar una cuadricula para facilitar la lectura.
plt.legend()  # Mostrar los nombres de los datos y curvas.
plt.tight_layout()  # Ajustar espacios para no recortar las etiquetas.
plt.savefig('figuras/ajustes_apendice.pdf')  # Guardar el grafico.
# 6. Dibujar los residuos absolutos como puntos sin unir.
# Se aplica abs solo al dibujar; res1, res2 y res3 conservan el signo.
plt.figure(figsize=(7, 4))  # Crear una segunda figura.
plt.scatter(theta, np.abs(res1), marker='o', label='Proporcional')
plt.scatter(theta, np.abs(res2), marker='s', label='Con constante')
plt.scatter(theta, np.abs(res3), marker='^', label='Recta')
plt.xlabel('Angulo (grados)')  # Eje horizontal: inclinacion.
plt.ylabel('Residuo absoluto (mV)')  # Eje vertical: magnitud del residuo.
plt.ylim(bottom=0)  # Empezar en cero, pues las magnitudes son positivas.
plt.grid(True)  # Agregar la cuadricula.
plt.legend()  # Identificar cada modelo por su marcador.
plt.tight_layout()  # Ajustar los margenes del grafico.
plt.savefig('figuras/residuos_apendice.pdf')  # Guardar los residuos.
plt.show()  # Abrir las dos figuras al ejecutar en una sesion grafica.
