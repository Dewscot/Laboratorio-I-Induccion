from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Lectura de los datos
carpeta = Path(__file__).resolve().parent
figuras = carpeta.parent / "figuras"
figuras.mkdir(exist_ok=True)
positivos = np.genfromtxt(carpeta / "picos_positivos_directos.txt")
negativos = np.genfromtxt(carpeta / "picos_negativos_directos.txt")
theta = positivos[:, 0]
Vmax = positivos[:, 1:3]
Vmin = negativos[:, 1:3]

# Estadística e incertidumbres
Vmax_prom = np.mean(Vmax, axis=1)
Vmin_prom = np.mean(Vmin, axis=1)
N = 2
var_max = np.var(Vmax, axis=1)
var_min = np.var(Vmin, axis=1)
sigma_max = np.sqrt(var_max)
sigma_min = np.sqrt(var_min)
dVmax_est = sigma_max / np.sqrt(N)
dVmin_est = sigma_min / np.sqrt(N)
dV_res = 0.01
dtheta = 0.5
dVmax = np.maximum(dVmax_est, dV_res)
dVmin = np.maximum(dVmin_est, dV_res)

# Modelos
def modelo1(theta, A):
    return A * np.sqrt(np.sin(np.deg2rad(theta)))

def modelo2(theta, A, b):
    return modelo1(theta, A) + b

def modelo3(theta, m, c):
    return m * theta + c

series = [(Vmax_prom, dVmax, "o", "tab:blue", "Máximos"),
          (np.abs(Vmin_prom), dVmin, "s", "tab:orange", "Magnitudes de mínimos")]
modelos = [modelo1, modelo2, modelo3]
titulos = ["Proporcional", "Con constante", "Lineal"]
theta_curva = np.linspace(theta.min(), theta.max(), 200)

# Ajustes, residuos y figuras
for i, (modelo, titulo) in enumerate(zip(modelos, titulos), 1):
    fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.4))
    for voltaje, dvoltaje, marca, color, etiqueta in series:
        parametros, covarianza = curve_fit(modelo, theta, voltaje)
        dparametros = np.sqrt(np.diag(covarianza))
        voltaje_modelo = modelo(theta, *parametros)
        residuos = voltaje - voltaje_modelo
        S = np.sum(residuos**2)
        print(i, etiqueta, "parámetros:", parametros, "incertidumbres:", dparametros, "S (mV²):", S)
        ax[0].errorbar(theta, voltaje, xerr=dtheta, yerr=dvoltaje, fmt=marca,
                       color=color, capsize=2, label=etiqueta, markersize=4)
        ax[0].plot(theta_curva, modelo(theta_curva, *parametros), color=color)
        ax[1].scatter(theta, residuos, marker=marca, color=color, s=18)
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
