"""Figuras y comparación para main_ampliado.tex; no modifica las originales."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
from scipy.special import ellipk, ellipe
from scipy.signal import lfilter
from numpy.polynomial.legendre import leggauss
from modelo_mecanico import calibrar, movimiento, tiempo_recorrido

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / 'figuras'
mechanics=calibrar()
# Parámetros aproximados aportados por el usuario; I y d del informe.
MU0=4*np.pi*1e-7
NH, IH, RH, H, N, RCAP = 125, 1.71, .20, .20, 90, .04
B0=MU0*NH*IH*RH**2/(RH**2+(H/2)**2)**1.5

def perfil_flujo(order=24, nang=96, ns=2401):
    s=np.linspace(0,1.20,ns)
    nodes, weights=leggauss(order)
    radii=(nodes+1)*RCAP/2
    phi=2*np.pi*(np.arange(nang)+.5)/nang
    u=(radii[:,None]*np.cos(phi)).ravel()
    w=(radii[:,None]*np.sin(phi)).ravel()
    area=np.repeat(weights*RCAP/2*radii*2*np.pi/nang,nang)
    rho=np.hypot(s[:,None]-.60+u,w)
    den=(RH+rho)**2+(H/2)**2
    q=4*RH*rho/den
    bz=MU0*NH*IH/(np.pi*np.sqrt(den))*(ellipk(q)+(RH**2-rho**2-(H/2)**2)/((RH-rho)**2+(H/2)**2)*ellipe(q))
    flux=bz@area
    return s,flux

S,FLUX=perfil_flujo()
GRAD=np.gradient(FLUX,S,edge_order=2)
def picos_fisicos(theta, filtered=True, dt=1e-4, mu=0., gamma=0.):
    t=np.arange(0,tiempo_recorrido(S[-1],theta,mu,gamma),dt)
    pos,vel=movimiento(t,theta,mu,gamma)
    emf=-N*np.interp(pos,S,GRAD)*vel*1000
    if filtered:
        # Entrada de impedancia alta, R propia e inductancia despreciables.
        decay=np.exp(-dt/.001)
        emf=lfilter([1-decay],[1,-decay],emf)
    return np.array([emf.max(),-emf.min()])
print(f'Helmholtz: B0={B0*1000:.6f} mT')
physical_angles=np.linspace(5,15,61)
physical=np.array([picos_fisicos(t) for t in physical_angles])
variants={name:np.array([picos_fisicos(t,mu=params['mu'],gamma=params['gamma'])
                                for t in physical_angles])
          for name,params in mechanics.items() if name!='ideal'}
np.savetxt(ROOT/'prediccion_helmholtz.csv',np.column_stack([physical_angles,physical]),delimiter=',',header='angulo_grados,pico_positivo_mV,magnitud_negativa_mV',comments='')

# Ambos lóbulos se comparan por sus magnitudes, con el mismo peso.
positive=np.loadtxt(ROOT/'picos_positivos_directos.txt')
negative=np.loadtxt(ROOT/'picos_negativos_directos.txt')
if positive.shape != negative.shape or positive.shape[1] != 3:
    raise ValueError('Los archivos directos deben contener ángulo y dos repeticiones.')
if not np.array_equal(positive[:,0],negative[:,0]) or not np.isfinite(np.r_[positive,negative]).all():
    raise ValueError('Los ángulos deben coincidir y los datos deben ser finitos.')
angles=np.r_[np.repeat(positive[:,0],2),np.repeat(negative[:,0],2)]
values=np.abs(np.r_[positive[:,1:].ravel(),negative[:,1:].ravel()])
valid=np.isfinite(values)
angles,values=angles[valid],values[valid]
theta=np.unique(angles)
# Igual peso para ambos lóbulos y sus dos repeticiones.
y=np.array([.5*(np.mean(np.abs(positive[positive[:,0]==t,1:]))+
                   np.mean(np.abs(negative[negative[:,0]==t,1:]))) for t in theta])
x=np.sqrt(np.sin(np.deg2rad(theta)))
grid=np.linspace(theta.min(),theta.max(),300)
xg=np.sqrt(np.sin(np.deg2rad(grid)))
fig,(ax,overview)=plt.subplots(1,2,figsize=(9,3.2))
fr,ar=plt.subplots(figsize=(7.5,2.2))
ax.scatter(angles,values,s=13,facecolors='none',edgecolors='.65',label='Picos absolutos')
ax.scatter(theta,y,s=22,c='black',label='Promedio por ángulo',zorder=5)
overview.scatter(theta,y,s=22,c='black',label='Promedio por ángulo',zorder=5)
rows=[]
models=[('Proporcional',x,xg,lambda z,a:a*z,1,'-'),
        ('Con constante',x,xg,lambda z,a,b:a*z+b,2,'--'),
        ('Lineal en ángulo',theta,grid,lambda z,a,b:a*z+b,2,':')]
for name,predictor,pg,fun,k,ls in models:
    pars,cov=curve_fit(fun,predictor,y)
    residual=y-fun(predictor,*pars)
    sse=float(residual@residual); n=len(y)
    cv=[]
    for i in range(n):
        keep=np.arange(n)!=i
        fit,_=curve_fit(fun,predictor[keep],y[keep])
        cv.append(y[i]-fun(predictor[i],*fit))
    rows.append(dict(modelo=name,parametros=';'.join(map(str,pars)),
                     errores_parametros=';'.join(map(str,np.sqrt(np.diag(cov)))),
                     RMSE=float(np.sqrt(sse/n)),MAE=float(np.mean(np.abs(residual))),
                     max_abs=float(np.max(np.abs(residual))),
                     RMSE_validacion=float(np.sqrt(np.mean(np.square(cv))))))
    ax.plot(grid,fun(pg,*pars),ls,label=name,lw=1.7)
    marker={'Proporcional':'o','Con constante':'s','Lineal en ángulo':'^'}[name]
    ar.plot(theta,np.abs(residual),linestyle='none',marker=marker,
            markerfacecolor='none',markersize=5,label=name)
# Se aplica exactamente la misma reducción a los dos extremos predichos.
styles={'ideal':('Sin rozamiento','#b02681','-'), 'rozamiento':('Rozamiento','#cf6c16',':'),
        'rozamiento_viscoso':('Con rozamiento','#168477','--')}
physical_errors=[]
for name in ('ideal','rozamiento_viscoso'):
    params=mechanics[name]
    label,color,ls=styles[name]
    curve=physical.mean(axis=1) if name=='ideal' else variants[name].mean(axis=1)
    overview.plot(physical_angles,curve,color=color,ls=ls,lw=1.7,label=label)
    predicted=np.array([picos_fisicos(t,mu=params['mu'],gamma=params['gamma']).mean() for t in theta])
    residual=y-predicted
    physical_errors.append(dict(modelo=name,RMSE=float(np.sqrt(np.mean(residual**2))),
                                MAE=float(np.mean(np.abs(residual))),
                                max_abs=float(np.max(np.abs(residual)))))
for axis in (ax,overview,ar):
    axis.set_xlabel('Ángulo (°)'); axis.grid(alpha=.2);axis.legend(fontsize=7)
ax.set(title='Ajustes a los picos absolutos',ylabel='Magnitud media (mV)')
overview.set(title='Predicción física (sin ajustar voltajes)',ylabel='Magnitud media (mV)')
ar.set_ylabel('Residuo absoluto (mV)');ar.set_ylim(bottom=0)
speed=ax.secondary_xaxis('top',functions=(lambda t:np.sqrt(2*9.81*.60*np.sin(np.deg2rad(t))),
                   lambda v:np.rad2deg(np.arcsin(np.clip(v*v/(2*9.81*.60),-1,1)))))
speed.set_xlabel('Rapidez ideal al centro (m/s)',fontsize=9)
fig.tight_layout();fr.tight_layout()
fig.savefig(OUT/'ajustes_ampliados.pdf',bbox_inches='tight')
fr.savefig(OUT/'residuos_ampliados.pdf',bbox_inches='tight')
for filename,results in [('comparacion_ajustes.csv',rows),('comparacion_predicciones_mecanicas.csv',physical_errors)]:
    with (ROOT/filename).open('w') as f:
        writer=csv.DictWriter(f,fieldnames=results[0].keys(),lineterminator="\n");writer.writeheader();writer.writerows(results)
np.savetxt(ROOT/'picos_absolutos_promedios.txt',np.c_[theta,y],
           header='angulo_grados promedio_magnitudes_mV',fmt='%.8f')
with (ROOT/'tabla_errores_ampliados.tex').open('w') as f:
    f.write(r"\begin{tabular}{@{}lrrrr@{}}"+'\n'+r"\toprule Modelo & RMSE & MAE & Máx. & CV \\"+'\n'+r"\midrule"+'\n')
    for row in rows:
        vals=' & '.join(f"{row[k]:.3f}".replace('.',',') for k in ('RMSE','MAE','max_abs','RMSE_validacion'))
        f.write(f"{row['modelo']} & {vals} "+r"\\"+'\n')
    f.write(r"\bottomrule\end{tabular}"+'\n')
with (ROOT/'tabla_predicciones_mecanicas.tex').open('w') as f:
    f.write(r"\begin{tabular}{@{}lrr@{}}"+'\n'+r"\toprule Mecánica & RMSE (mV) & MAE (mV) \\"+'\n'+r"\midrule"+'\n')
    for row in physical_errors:
        vals=' & '.join(f"{row[k]:.3f}".replace('.',',') for k in ('RMSE','MAE'))
        f.write(f"{styles[row['modelo']][0]} & {vals} "+r"\\"+'\n')
    f.write(r"\bottomrule\end{tabular}"+'\n')
for row in rows: print('Ajuste absoluto:',row)
for row in physical_errors: print('Predicción absoluta:',row)

# Comprobación visual de la calibración y de la transferencia a inducción.
data=np.loadtxt(ROOT/'datos_lab2_tiempos.txt',skiprows=2)
figm,(at,av)=plt.subplots(1,2,figsize=(9,3.4))
for xf,marker,label in [(90,'o','Lab. 2: 0,695 m'),(70,'s','Lab. 2: 0,495 m')]:
    select=data[:,2]==xf
    at.errorbar(data[select,0],data[select,4],xerr=.5,yerr=.30,fmt=marker,
                color='black',mfc='white' if xf==70 else 'black',ms=4,capsize=2,label=label)
angle_grid=np.linspace(1,15,150)
styles={'ideal':('Sin rozamiento','#b02681','-'), 'rozamiento':('Rozamiento','#cf6c16',':'),
        'rozamiento_viscoso':('Con rozamiento','#168477','--')}
for name,params in mechanics.items():
    label,color,ls=styles[name]
    agrid=angle_grid[angle_grid<=10]
    at.plot(agrid,[tiempo_recorrido(.695,t,params['mu'],params['gamma']) for t in agrid],color=color,ls=ls,label=label)
    speeds=[]
    for angle in angle_grid:
        time=tiempo_recorrido(.60,angle,params['mu'],params['gamma'])
        speeds.append(float(movimiento(time,angle,params['mu'],params['gamma'])[1]))
    av.plot(angle_grid,speeds,color=color,ls=ls,label=label)
av.axvspan(10,15,color='.8',alpha=.25,label='Fuera del rango de lab. 2')
at.set(xlabel='Ángulo (°)',ylabel='Tiempo (s)',title='Lab. 2: curvas para 0,695 m')
av.set(xlabel='Ángulo (°)',ylabel='Rapidez al centro (m/s)',title='Inducción: recorrido de 0,60 m')
for axis in (at,av):axis.grid(alpha=.2);axis.legend(fontsize=7)
figm.tight_layout();figm.savefig(OUT/'calibracion_mecanica.pdf',bbox_inches='tight')
