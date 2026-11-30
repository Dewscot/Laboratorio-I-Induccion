"""Ajustes de induccion con curve_fit, siguiendo los cuadernos de la clase 14.

Ejecutar desde cualquier carpeta: python3 /ruta/al/proyecto/analisis/ajuste_curvas.py
Requiere NumPy, SciPy y Matplotlib. Guarda figuras junto a las del informe.
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit


def minimos_cuadrados(X, Y, con_constante=True):
    """Devuelve pendiente, intercepto y sus errores formales (igual peso).

    Los errores se estiman con la dispersion residual; no representan la
    incertidumbre instrumental. Si se fija el intercepto en cero, su error
    tambien se devuelve como cero porque no es un parametro ajustado.
    """
    if con_constante:
        def modelo(x, a1, a0):
            return a1 * x + a0
        parametros, matriz = curve_fit(modelo, X, Y)
        a1, a0 = parametros
        error_a1, error_a0 = np.sqrt(np.diagonal(matriz))
    else:
        def modelo(x, a1):
            return a1 * x
        parametros, matriz = curve_fit(modelo, X, Y)
        a1 = parametros[0]
        error_a1 = np.sqrt(matriz[0, 0])
        a0, error_a0 = 0.0, 0.0
    return a1, a0, error_a1, error_a0


def main():
    carpeta = Path(__file__).resolve().parent
    figuras = carpeta.parent / 'figuras'

    # 1. Leer angulo [grados] y dos repeticiones [mV] por archivo.
    positivos = np.genfromtxt(carpeta / 'picos_positivos_directos.txt')
    negativos = np.genfromtxt(carpeta / 'picos_negativos_directos.txt')
    if (positivos.ndim != 2 or positivos.shape != negativos.shape
            or positivos.shape[1] != 3
            or not np.isfinite([positivos, negativos]).all()
            or not np.array_equal(positivos[:, 0], negativos[:, 0])):
        raise ValueError('Se requieren angulos coincidentes y dos picos finitos por fila.')

    # 2. Promediar los cuatro valores absolutos, sin excluir ningun pico.
    theta = positivos[:, 0]
    Y = (np.abs(positivos[:, 1]) + np.abs(positivos[:, 2])
         + np.abs(negativos[:, 1]) + np.abs(negativos[:, 2])) / 4
    rads = theta * np.pi / 180
    X = np.sqrt(np.sin(rads))
    h = np.linspace(theta.min(), theta.max(), 300)

    # 3. Los tres modelos son rectas respecto de su variable X.
    nombres = ['Proporcional', 'Con constante', 'Lineal en angulo']
    variables = [X, X, theta]
    curvas_X = [np.sqrt(np.sin(h * np.pi / 180)),
                np.sqrt(np.sin(h * np.pi / 180)), h]
    constantes = [False, True, True]
    estilos = ['-', '--', ':']
    marcas = ['o', 's', '^']

    fig, ax = plt.subplots(figsize=(6, 3.2))
    fig_res, ax_res = plt.subplots(figsize=(6, 2.6))
    for datos in [positivos, negativos]:
        for j in [1, 2]:
            ax.scatter(theta, np.abs(datos[:, j]), s=13,
                       facecolors='none', edgecolors='0.65')
    ax.scatter(theta, Y, color='black', s=22, label='Promedio por angulo', zorder=5)

    # 4. Ajustar, evaluar y graficar. Los residuos se muestran sin unir.
    for i in range(3):
        a1, a0, error_a1, error_a0 = minimos_cuadrados(
            variables[i], Y, constantes[i])
        Y_pred = a0 + a1 * variables[i]
        residuos = Y - Y_pred
        rmse = np.sqrt(np.mean(residuos**2))
        print(f'{nombres[i]}: a1 = {a1:.6f} +/- {error_a1:.6f}; '
              f'a0 = {a0:.6f} +/- {error_a0:.6f}; RMSE = {rmse:.6f} mV')
        # a1: mV para X=sqrt(sin(theta)); mV/grado para X=theta. a0: mV.
        ax.plot(h, a0 + a1 * curvas_X[i], estilos[i], label=nombres[i])
        ax_res.plot(theta, np.abs(residuos), linestyle='none',
                    marker=marcas[i], markerfacecolor='none', label=nombres[i])

    ax.set_ylabel('Magnitud media (mV)')
    ax_res.set_ylabel('Residuo absoluto (mV)')
    ax_res.set_ylim(bottom=0)
    for eje in [ax, ax_res]:
        eje.set_xlabel('Angulo (grados)')
        eje.grid(alpha=0.2)
        eje.legend(fontsize=8)
    figuras.mkdir(exist_ok=True)
    fig.tight_layout()
    fig_res.tight_layout()
    fig.savefig(figuras / 'ajuste_curvas.pdf', bbox_inches='tight')
    fig_res.savefig(figuras / 'residuos_ajuste_curvas.pdf', bbox_inches='tight')
    plt.close(fig)
    plt.close(fig_res)


if __name__ == '__main__':
    main()
