import numpy as np
import matplotlib.pyplot as plt

datos = np.genfromtxt('datos_para_informe(masa_truncada).txt')
m = datos[:, 0]
x = datos[:, 1]
dm = datos[:, 2]
dx = datos[:, 3]

a1 = (np.mean(m*x) - np.mean(m)*np.mean(x)) / (np.mean(m**2) - np.mean(m)**2)
a0 = np.mean(x) - a1*np.mean(m)

print(a1, a0)

h = np.linspace(np.min(m), np.max(m), 100)

plt.scatter(m, x, color='red', label='Datos Experimentales')
plt.xlabel('masa [g]')
plt.ylabel('Estiramiento del resorte [cm]')
plt.plot(h, a0 + a1*h)
plt.errorbar(m, x, xerr=dm, yerr=dx, fmt='.', color='black', label='Error de medición (masa y estiramiento)')
plt.grid(True)
plt.legend()
plt.show()