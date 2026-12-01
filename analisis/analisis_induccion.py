import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from pathlib import Path

# Lectura de los datos
carpeta = Path(__file__).resolve().parent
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

# Modelo 1
def modelo1(theta, A):
    return A * np.sqrt(np.sin(np.deg2rad(theta)))

param1_max, cov1_max = curve_fit(modelo1, theta, Vmax_prom)
param1_min, cov1_min = curve_fit(modelo1, theta, np.abs(Vmin_prom))

dparam1_max = np.sqrt(np.diag(cov1_max))
dparam1_min = np.sqrt(np.diag(cov1_min))

Vmax_modelo1 = modelo1(theta, *param1_max)
Vmin_modelo1 = modelo1(theta, *param1_min)

res1_max = Vmax_prom - Vmax_modelo1
res1_min = np.abs(Vmin_prom) - Vmin_modelo1

S1_max = np.sum(res1_max**2)
S1_min = np.sum(res1_min**2)

print("Modelo 1 - Máximos:", param1_max, "+/-", dparam1_max, "S:", S1_max)
print("Modelo 1 - Mínimos:", param1_min, "+/-", dparam1_min, "S:", S1_min)

# Modelo 2
def modelo2(theta, A, b):
    return A * np.sqrt(np.sin(np.deg2rad(theta))) + b

param2_max, cov2_max = curve_fit(modelo2, theta, Vmax_prom)
param2_min, cov2_min = curve_fit(modelo2, theta, np.abs(Vmin_prom))

dparam2_max = np.sqrt(np.diag(cov2_max))
dparam2_min = np.sqrt(np.diag(cov2_min))

Vmax_modelo2 = modelo2(theta, *param2_max)
Vmin_modelo2 = modelo2(theta, *param2_min)

res2_max = Vmax_prom - Vmax_modelo2
res2_min = np.abs(Vmin_prom) - Vmin_modelo2

S2_max = np.sum(res2_max**2)
S2_min = np.sum(res2_min**2)

print("Modelo 2 - Máximos:", param2_max, "+/-", dparam2_max, "S:", S2_max)
print("Modelo 2 - Mínimos:", param2_min, "+/-", dparam2_min, "S:", S2_min)

# Modelo 3
def modelo3(theta, m, c):
    return m * theta + c

param3_max, cov3_max = curve_fit(modelo3, theta, Vmax_prom)
param3_min, cov3_min = curve_fit(modelo3, theta, np.abs(Vmin_prom))

dparam3_max = np.sqrt(np.diag(cov3_max))
dparam3_min = np.sqrt(np.diag(cov3_min))

Vmax_modelo3 = modelo3(theta, *param3_max)
Vmin_modelo3 = modelo3(theta, *param3_min)

res3_max = Vmax_prom - Vmax_modelo3
res3_min = np.abs(Vmin_prom) - Vmin_modelo3

S3_max = np.sum(res3_max**2)
S3_min = np.sum(res3_min**2)

print("Modelo 3 - Máximos:", param3_max, "+/-", dparam3_max, "S:", S3_max)
print("Modelo 3 - Mínimos:", param3_min, "+/-", dparam3_min, "S:", S3_min)

# Visualización y exportación
plt.style.use("bmh")
figuras = carpeta.parent / "figuras"
figuras.mkdir(exist_ok=True)

theta_curva = np.linspace(theta.min(), theta.max(), 200)

modelos = [modelo1, modelo2, modelo3]
titulos = ["Proporcional", "Con constante", "Lineal"]
params_max = [param1_max, param2_max, param3_max]
params_min = [param1_min, param2_min, param3_min]
res_max = [res1_max, res2_max, res3_max]
res_min = [res1_min, res2_min, res3_min]

for i in range(3):
    modelo = modelos[i]
    fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.4))

    # Panel izquierdo: datos experimentales con incertidumbre.
    ax[0].errorbar(theta, Vmax_prom, xerr=dtheta, yerr=dVmax,
                   fmt="o", color="tab:blue", capsize=2,
                   label="Máximos", markersize=4)
    ax[0].errorbar(theta, np.abs(Vmin_prom), xerr=dtheta, yerr=dVmin,
                   fmt="s", color="tab:orange", capsize=2,
                   label="Magnitudes de mínimos", markersize=4)

    # Curvas de los ajustes ya calculados.
    curva_max = modelo(theta_curva, *params_max[i])
    curva_min = modelo(theta_curva, *params_min[i])
    ax[0].plot(theta_curva, curva_max, color="tab:blue")
    ax[0].plot(theta_curva, curva_min, color="tab:orange")

    # Panel derecho: residuos y línea de referencia en cero.
    ax[1].scatter(theta, res_max[i], color="tab:blue", s=18)
    ax[1].scatter(theta, res_min[i], color="tab:orange", marker="s", s=18)
    ax[1].axhline(0, color="black", linestyle="--", linewidth=0.8)

    # Formato común para que las figuras sean comparables.
    ax[0].set(title=titulos[i], ylabel="Magnitud del voltaje (mV)",
              ylim=(2.5, 8.6))
    ax[1].set(title="Residuos", ylabel="Residuo (mV)", ylim=(-1.05, 1.65))
    ax[0].legend(fontsize=8, loc="upper left")
    for eje in ax:
        eje.set(xlabel="Ángulo (°)", xlim=(4.3, 15.7),
                xticks=[5, 7, 9, 11, 13, 15])
        eje.grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(figuras / f"modelo_{i+1}.pdf", bbox_inches="tight")
    plt.close(fig)
