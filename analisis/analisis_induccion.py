from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Datos e incertidumbres
carpeta = Path(__file__).resolve().parent
figuras = carpeta.parent / "figuras"
figuras.mkdir(exist_ok=True)
positivos = np.genfromtxt(carpeta / "picos_positivos_directos.txt")
negativos = np.genfromtxt(carpeta / "picos_negativos_directos.txt")
theta = positivos[:, 0]
Vmax, Vmin = positivos[:, 1:3], negativos[:, 1:3]
Vmax_prom, Vmin_prom = np.mean(Vmax, axis=1), np.mean(Vmin, axis=1)
dVmax = np.maximum(np.std(Vmax, axis=1)/np.sqrt(2), 0.01)
dVmin = np.maximum(np.std(Vmin, axis=1)/np.sqrt(2), 0.01)
dtheta = 0.5

# Modelos
def modelo1(theta, A): return A*np.sqrt(np.sin(np.deg2rad(theta)))
def modelo2(theta, A, b): return modelo1(theta, A) + b
def modelo3(theta, m, c): return m*theta + c

series = [(Vmax_prom, dVmax, "o", "tab:blue", "Máximos"),
          (np.abs(Vmin_prom), dVmin, "s", "tab:orange", "Magnitudes de mínimos")]
modelos = [modelo1, modelo2, modelo3]
titulos = ["Proporcional", "Con constante", "Lineal"]
theta_curva = np.linspace(theta.min(), theta.max(), 200)

# Ajustes, residuos y figuras
for i, (modelo, titulo) in enumerate(zip(modelos, titulos), 1):
    fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.4))
    for y, dy, marca, color, etiqueta in series:
        p, cov = curve_fit(modelo, theta, y)
        dp = np.sqrt(np.diag(cov))
        r = y - modelo(theta, *p)
        S = np.sum(r**2)
        print(i, etiqueta, "parámetros:", p, "errores:", dp, "S:", S)
        ax[0].errorbar(theta, y, xerr=dtheta, yerr=dy, fmt=marca,
                       color=color, capsize=2, label=etiqueta, markersize=4)
        ax[0].plot(theta_curva, modelo(theta_curva, *p), color=color)
        ax[1].scatter(theta, r, marker=marca, color=color, s=18)
    ax[0].set(title=titulo, ylabel="Magnitud del voltaje (mV)", ylim=(2.5, 8.6))
    ax[1].set(title="Residuos", ylabel="Residuo (mV)", ylim=(-1.05, 1.65))
    ax[0].legend(fontsize=8, loc="upper left")
    ax[1].axhline(0, color="black", linestyle="--", linewidth=0.8)
    for eje in ax:
        eje.set(xlabel="Ángulo (°)", xlim=(4.3, 15.7), xticks=[5, 7, 9, 11, 13, 15])
        eje.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(figuras / f"modelo_{i}.pdf", bbox_inches="tight")
    plt.close(fig)
