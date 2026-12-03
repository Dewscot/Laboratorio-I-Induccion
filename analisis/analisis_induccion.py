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

# Modelo 1: ajuste ponderado
def modelo1(theta, A):
    return A * np.sqrt(np.sin(np.deg2rad(theta)))

param1_max, cov1_max = curve_fit(modelo1, theta, Vmax_prom,
                                 sigma=dVmax, absolute_sigma=True)
param1_min, cov1_min = curve_fit(modelo1, theta, np.abs(Vmin_prom),
                                 sigma=dVmin, absolute_sigma=True)

dparam1_max = np.sqrt(np.diag(cov1_max))
dparam1_min = np.sqrt(np.diag(cov1_min))

Vmax_modelo1 = modelo1(theta, *param1_max)
Vmin_modelo1 = modelo1(theta, *param1_min)

res1_max = Vmax_prom - Vmax_modelo1
res1_min = np.abs(Vmin_prom) - Vmin_modelo1

chi1_max = np.sum((res1_max/dVmax)**2)
chi1_min = np.sum((res1_min/dVmin)**2)
chi1_red_max = chi1_max / (len(theta) - 1)
chi1_red_min = chi1_min / (len(theta) - 1)

print("Modelo 1 - Máximos:", param1_max, "+/-", dparam1_max)
print(f"Chi cuadrado reducido: {chi1_red_max:.1f}")
print("Modelo 1 - Mínimos:", param1_min, "+/-", dparam1_min)
print(f"Chi cuadrado reducido: {chi1_red_min:.1f}")

# Modelo 2: ajuste ponderado
def modelo2(theta, A, b):
    return A * np.sqrt(np.sin(np.deg2rad(theta))) + b

param2_max, cov2_max = curve_fit(modelo2, theta, Vmax_prom,
                                 sigma=dVmax, absolute_sigma=True)
param2_min, cov2_min = curve_fit(modelo2, theta, np.abs(Vmin_prom),
                                 sigma=dVmin, absolute_sigma=True)

dparam2_max = np.sqrt(np.diag(cov2_max))
dparam2_min = np.sqrt(np.diag(cov2_min))

Vmax_modelo2 = modelo2(theta, *param2_max)
Vmin_modelo2 = modelo2(theta, *param2_min)

res2_max = Vmax_prom - Vmax_modelo2
res2_min = np.abs(Vmin_prom) - Vmin_modelo2

chi2_max = np.sum((res2_max/dVmax)**2)
chi2_min = np.sum((res2_min/dVmin)**2)
chi2_red_max = chi2_max / (len(theta) - 2)
chi2_red_min = chi2_min / (len(theta) - 2)

print("Modelo 2 - Máximos:", param2_max, "+/-", dparam2_max)
print(f"Chi cuadrado reducido: {chi2_red_max:.1f}")
print("Modelo 2 - Mínimos:", param2_min, "+/-", dparam2_min)
print(f"Chi cuadrado reducido: {chi2_red_min:.1f}")

# Visualización y exportación
plt.style.use("bmh")
figuras = carpeta.parent / "figuras"
figuras.mkdir(exist_ok=True)

theta_curva = np.linspace(theta.min(), theta.max(), 200)

modelos = [modelo1, modelo2]
titulos = ["Proporcional", "Con constante"]
params_max = [param1_max, param2_max]
params_min = [param1_min, param2_min]
res_max = [res1_max, res2_max]
res_min = [res1_min, res2_min]

for i in range(len(modelos)):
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
    ax[1].set(title="Residuos", ylabel="Residuo (mV)", ylim=(-1.05, 1.9))
    ax[0].legend(fontsize=8, loc="upper left")
    for eje in ax:
        eje.set(xlabel="Ángulo (°)", xlim=(4.3, 15.7),
                xticks=[5, 7, 9, 11, 13, 15])
        eje.grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(figuras / f"modelo_{i+1}.pdf", bbox_inches="tight")
    plt.close(fig)

# Predicciones fuera del intervalo experimental
# Ejemplo de extrapolación a 60 grados.
theta_pred = 60
pred1_max = modelo1(theta_pred, *param1_max)
pred1_min = modelo1(theta_pred, *param1_min)
pred2_max = modelo2(theta_pred, *param2_max)
pred2_min = modelo2(theta_pred, *param2_min)

print(f"Predicciones a {theta_pred} grados (mV):")
print(f"Modelo 1: max = {pred1_max:.2f}, min = {pred1_min:.2f}")
print(f"Modelo 2: max = {pred2_max:.2f}, min = {pred2_min:.2f}")

# Líneas discontinuas en el intervalo sin mediciones.
theta_ext = np.linspace(theta.max(), theta_pred, 200)
fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.4), sharey=True)
for eje, y, dy, parametros, titulo in [
    (ax[0], Vmax_prom, dVmax, params_max, "Máximos"),
    (ax[1], np.abs(Vmin_prom), dVmin, params_min, "Magnitudes de mínimos")]:
    eje.axvspan(theta.max(), theta_pred, color="gray", alpha=0.12)
    eje.errorbar(theta, y, xerr=dtheta, yerr=dy, fmt="o",
                 color="0.28", alpha=0.65, elinewidth=0.7,
                 capsize=1, capthick=0.7, markersize=2.5, label="Datos")
    for i, color in enumerate(["tab:blue", "tab:orange"]):
        eje.plot(theta_curva, modelos[i](theta_curva, *parametros[i]),
                 color=color, label=f"Modelo {i+1}")
        eje.plot(theta_ext, modelos[i](theta_ext, *parametros[i]),
                 color=color, linestyle="--")
    eje.set(title=titulo, xlabel="Ángulo (°)", xlim=(4, 61),
            xticks=[5, 15, 30, 45, 60], ylim=(2.5, 15))
    eje.legend(fontsize=8, loc="upper left")
ax[0].set_ylabel("Magnitud del voltaje (mV)")
fig.tight_layout()
fig.savefig(figuras / "extrapolacion.pdf", bbox_inches="tight")
plt.close(fig)
