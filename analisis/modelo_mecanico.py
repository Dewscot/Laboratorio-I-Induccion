"""Calibración mecánica independiente con los tiempos del laboratorio 2.

Entrada: copia de datos/datos_plano_promedios.txt del laboratorio 2.
No usa los voltajes de inducción para estimar los parámetros mecánicos.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import brentq, least_squares

G = 9.81
ROOT = Path(__file__).resolve().parent

def movimiento(t, theta, mu=0., gamma=0.):
    """s y v desde reposo; mu resistencia efectiva y gamma=b/m en s^-1."""
    t = np.asarray(t)
    a = G*(np.sin(np.deg2rad(theta))-mu*np.cos(np.deg2rad(theta)))
    if a <= 0:
        return np.zeros_like(t), np.zeros_like(t)
    if gamma < 1e-9:
        return .5*a*t*t, a*t
    z = gamma*t
    # La serie evita cancelación en s para gamma*t pequeño.
    small = np.abs(z) < 1e-3
    factor = np.empty_like(z, dtype=float)
    factor[small] = t[small]**2*(.5-z[small]/6+z[small]**2/24-z[small]**3/120)
    factor[~small] = (z[~small]+np.expm1(-z[~small]))/gamma**2
    return a*factor, -a*np.expm1(-z)/gamma

def tiempo_recorrido(d, theta, mu=0., gamma=0.):
    a = G*(np.sin(np.deg2rad(theta))-mu*np.cos(np.deg2rad(theta)))
    if a <= 0:
        return 1e5
    if gamma < 1e-9:
        return np.sqrt(2*d/a)
    return brentq(lambda t:float(movimiento(t,theta,mu,gamma)[0])-d,
                  0, max(100,2*d*gamma/a+10),xtol=1e-11)

def calibrar():
    data=np.loadtxt(ROOT/'datos_lab2_tiempos.txt',skiprows=2)
    theta=data[:,0]; dist=(data[:,2]-20.5)/100; times=data[:,4]
    unique, index=np.unique(theta,return_inverse=True)
    results={}
    for name, air in [('rozamiento',False),('rozamiento_viscoso',True)]:
        # Los dos recorridos de 5° comparten la misma inclinación verdadera.
        def residual(p):
            mu=p[0]; gamma=p[1] if air else 0
            angles=p[2:] if air else p[1:]
            predicted=np.array([tiempo_recorrido(d,a,mu,gamma)
                                for d,a in zip(dist,angles[index])])
            return np.r_[(predicted-times)/.30,(angles-unique)/.5]
        start=np.r_[[.004,.05] if air else [.004],unique]
        low=np.r_[[0,0] if air else [0],np.maximum(.05,unique-3)]
        high=np.r_[[.1,10] if air else [.1],unique+3]
        opt=least_squares(residual,start,bounds=(low,high),
                          ftol=1e-11,xtol=1e-11,gtol=1e-11)
        cov=np.linalg.pinv(opt.jac.T@opt.jac)
        errors=np.sqrt(np.diag(cov))
        results[name]={'mu':float(opt.x[0]),'gamma':float(opt.x[1]) if air else 0.,
                       'error_mu_formal':float(errors[0]),
                       'error_gamma_formal':float(errors[1]) if air else None,
                       'suma_residuos_normalizados':float(opt.fun@opt.fun),
                       'angulos_latentes_grados':opt.x[2 if air else 1:].tolist()}
    # Ajuste ideal permitiendo la misma incertidumbre angular para comparación justa.
    def ideal_residual(angles):
        pred=np.array([tiempo_recorrido(d,a) for d,a in zip(dist,angles[index])])
        return np.r_[(pred-times)/.30,(angles-unique)/.5]
    ideal=least_squares(ideal_residual,unique,bounds=(np.maximum(.05,unique-3),unique+3))
    results['ideal']={'mu':0.,'gamma':0.,'suma_residuos_normalizados':float(ideal.fun@ideal.fun)}
    (ROOT/'calibracion_mecanica.json').write_text(json.dumps(results,indent=2)+'\n')
    return results

if __name__=='__main__':
    print(json.dumps(calibrar(),indent=2))
