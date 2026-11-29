import numpy as np
import matplotlib.pyplot as plt

# Recuerda colocar el ángulo en radianes. Numpy opera en esa medida.
# Para pasar de grados a radianes, multiplica los pi y divide por 180.

theta = np.array([1.00, 2.50, 3.00, 5.00, 7.50, 10.0])
x = 1.01
t = np.array([3.22, 1.84, 1.66, 1.36, 1.22, 1.03])
rads = theta * (np.pi / 180)
X = np.sin(rads)
Y = (2 * x) / t**2

# Cálculo de la pendiente (a1) y el intercepto (a0)
a1 = (np.mean(X * Y) - np.mean(X) * np.mean(Y)) / (np.mean(X**2) - np.mean(X)**2)
a0 = np.mean(Y) - a1*np.mean(X)

# --- CÁLCULO DEL ERROR ESTÁNDAR DE LA PENDIENTE (g) ---
# 1. Valores predichos por el modelo para cada X
Y_pred = a0 + a1 * X

# 2. Grados de libertad (N - 2 para regresión lineal con 2 parámetros: a0 y a1)
N = len(X)
grados_libertad = N - 2

# 3. Suma de los residuos al cuadrado (SSE)
sse = np.sum((Y - Y_pred)**2)

# 4. Varianza de los residuos y error estándar de la pendiente
sigma_res_cuadrada = sse / grados_libertad
suma_cuadrados_X = np.sum((X - np.mean(X))**2)
error_a1 = np.sqrt(sigma_res_cuadrada / suma_cuadrados_X)
# ------------------------------------------------------

h = np.linspace(np.min(X), np.max(X), 1000)

print(f"Valor experimental de g (pendiente a1): {a1:.4f} m/s^2")
print(f"Error estándar de g (error de a1): ± {error_a1:.4f} m/s^2")
print(f"El intercepto con el eje y (a0) es: {a0:.4f}")

plt.scatter(X, Y, color='red', label='Datos experimentales')
plt.plot(h, a0 + a1*h, label=f'Ajuste Lineal ($g = {a1:.2f} \pm {error_a1:.2f}$)')
plt.xlabel(r'$\sin(\theta)$')
plt.ylabel('$2x / t^{2}$')
plt.grid(True)
plt.legend()
plt.show()