import numpy as np
import matplotlib.pyplot as plt
plt.style.use("bmh")

# 1. Lectura de datos y parametros de la experiencia
datos = np.genfromtxt("datos_gravedad.txt", skip_header=2)

angulo = datos[:, 0]
u_theta_grados = datos[:, 1]
xf_cm = datos[:, 2]
u_xf_cm = datos[:, 3]
t = datos[:, 4]              # Tiempos usados

x0_cm = 20.5       # Referencia medida una sola vez
u_x0_cm = 0.05     # Incertidumbre instrumental (mitad de 0.1 cm)
u_t = 0.30         # Estimacion personal del cronometraje (s)

# 2. Conversiones: longitudes en metros y angulos en radianes
d = (xf_cm - x0_cm) / 100
u_xf = u_xf_cm / 100
u_x0 = u_x0_cm / 100
theta = angulo*(np.pi/180)
u_theta = u_theta_grados*(np.pi/180)

# 3. Calculos fisicos: carrito desde reposo y modelo ideal
X = np.sin(theta)
a = 2 * d / t**2
g_i = a / X

# 4. Propagacion por derivadas parciales, con variables independientes
u_d = np.sqrt(u_xf**2 + u_x0**2)
u_a = a * np.sqrt((u_d / d)**2 + (2 * u_t / t)**2)
u_g_i = g_i * np.sqrt((u_a / a)**2 + (u_theta / np.tan(theta))**2)
u_X = np.abs(np.cos(theta)) * u_theta

print(u_d)
print(u_a)
print(u_g_i)
print(u_X)

# 5. Ajuste por minimos cuadrados: a = g*X
g = np.polyfit(X, g_i, 0, w=X)[0]
print(f"g = {g:.2f} m/s^2")


# 6. Grafica: barras de error y recta del ajuste
X_recta = np.linspace(0, 1.08 * X.max(), 100)
plt.figure(figsize=(4, 2.8))
plt.errorbar(X, a, xerr=u_X, yerr=u_a, fmt="o", color="black", capsize=3, label="Mediciones")
plt.plot(X_recta, g * X_recta, label=f"Ajuste: g = {g:.2f} m/s$^2$")
plt.xlabel(r"$\sin\theta$")
plt.ylabel(r"Aceleracion $a$ (m/s$^2$)")
plt.grid(True, alpha=0.25)
plt.legend(fontsize=8)
plt.tight_layout()
plt.savefig("ajuste_gravedad.pdf", bbox_inches="tight")
plt.show()
