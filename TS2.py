# -*- coding: utf-8 -*-
"""
Created on Sun Aug 31 16:39:47 2025

@author: Augusto
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import square

def mi_funcion_sin(vmax=1.0, dc=0.0, ff=1.0, ph=0.0, nn=1000, fs=1000.0, como_columna=True):
    tt = np.arange(nn, dtype=float) / float(fs)
    xx = dc + vmax * np.sin(2 * np.pi * ff * tt + ph)
    if como_columna:
        tt = tt.reshape(-1, 1)
        xx = xx.reshape(-1, 1)
    return tt, xx
def mi_funcion_esc(t=0, ancho=10):
    Xc = np.zeros(t)       
    Xc[:ancho] = 1          
    T = np.arange(t)       
    return T, Xc

def mi_funcion_cuad(vmax=1.0, dc=0.0, ff=4000.0, ph=0.0, nn=1, fs=100000.0, como_columna=False):
    tt = np.arange(nn, dtype=float) / float(fs)
    xcuad = dc + vmax * square(2 * np.pi * ff * tt + ph)
    if como_columna:
        tt = tt.reshape(-1, 1)
        xcuad = xcuad.reshape(-1, 1) 
    return tt, xcuad

if __name__ == "__main__":
    N = 150       # cantidad de muestras
    fs = 60000    # frecuencia de muestreo
    F = 2000      # frecuencia 
    u=1000
    delta=np.zeros(N)
    delta[0]=1
    tt, xx = mi_funcion_sin(vmax=1, dc=0, ff=F, ph=0, nn=N, fs=fs, como_columna=False)
    tt2, xx2 = mi_funcion_sin(vmax=1, dc=0, ff=F/2, ph=0, nn=N, fs=fs, como_columna=False)
    XXmod=xx*xx2
    tt3, xx3 = mi_funcion_sin(vmax=2, dc=0, ff=F, ph=np.pi/2, nn=N, fs=fs, como_columna=False)
    E=(1/N)*np.sum(xx**2)*0.75
    H=np.clip(xx,a_min=-E,a_max=E, out=None)
    tt4, xx4 = mi_funcion_esc(t=N, ancho=10)
    tt5, xx5 = mi_funcion_cuad(nn=N, fs=fs)
    tt_u, x2x = mi_funcion_sin(vmax=1, dc=0, ff=F, ph=0, nn=u, fs=fs, como_columna=False)
Y= np.zeros(N, dtype=float)
Y2= np.zeros(N, dtype=float)
Y3= np.zeros(N, dtype=float)
Y4= np.zeros(N, dtype=float)
Y5= np.zeros(N, dtype=float)
Y6= np.zeros(N, dtype=float)
YDelta=np.zeros(N, dtype=float)
n=0
Yr1=np.zeros(N, dtype=float)
P2Y0= np.zeros(N, dtype=float)
P2Y1= np.zeros(N, dtype=float)
P2Y2= np.zeros(N, dtype=float)
P2Y3= np.zeros(u, dtype=float)
    ## ejercicio 1 
while n< N:
    PT=xx[n]
    ST=xx[n-1] if n-1>= 0 else 0
    TT=xx[n-2] if n-2>= 0 else 0
    CT=Y[n-1] if n-1>= 0 else 0
    CTT=Y[n-2] if n-2>= 0 else 0
    Y[n]=3*1e-2*PT+5*1e-2*ST+3*1e-2*TT+1.5*CT-0.5*CTT
    n+=1
plt.figure(1)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [1]=Señal de salida para sinusoidal de 2KHz ")   
plt.plot(tt,Y)

plt.figure(2)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [2]=Señal de salida para sinusoidal de 2KHz ploteada con la sinusoidal")   
plt.plot(tt,Y)
plt.plot(tt,xx)

n=0
while n< N:
    PT=xx3[n]
    ST=xx3[n-1] if n-1>= 0 else 0
    TT=xx3[n-2] if n-2>= 0 else 0
    CT=Y2[n-1] if n-1>= 0 else 0
    CTT=Y2[n-2] if n-2>= 0 else 0
    Y2[n]=3*1e-2*PT+5*1e-2*ST+3*1e-2*TT+1.5*CT-0.5*CTT
    n+=1
    
plt.figure(3)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [3]=Señal de salida para sinusoidal de 2KHz amplificada y desfazada en π/2 ")   
plt.plot(tt,Y2)

plt.figure(4)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [4]=Señal de salida para sinusoidal de 2KHz  amplificada y desfazada en π/2 ploteada con la sinusoidal")   
plt.plot(tt,Y2)
plt.plot(tt,xx3)

n=0
while n< N:
    PT=XXmod[n]
    ST=XXmod[n-1] if n-1>= 0 else 0
    TT=XXmod[n-2] if n-2>= 0 else 0
    CT=Y3[n-1] if n-1>= 0 else 0
    CTT=Y3[n-2] if n-2>= 0 else 0
    Y3[n]=3*1e-2*PT+5*1e-2*ST+3*1e-2*TT+1.5*CT-0.5*CTT
    n+=1

plt.figure(5)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [5]=Señal de salida para señal sinusoidal modulada en amplitud por otra señal sinusoidal de la mitad de la frecuencia ")   
plt.plot(tt,Y3)

plt.figure(6)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [6]=Señal de salida para sinusoidal  modulada en amplitud por otra señal sinusoidal de la mitad de la frecuencia ploteada con la sinusoidal")   
plt.plot(tt,Y3)
plt.plot(tt,XXmod)

n=0
while n< N:
    PT=H[n]
    ST=H[n-1] if n-1>= 0 else 0
    TT=H[n-2] if n-2>= 0 else 0
    CT=Y4[n-1] if n-1>= 0 else 0
    CTT=Y4[n-2] if n-2>= 0 else 0
    Y4[n]=3*1e-2*PT+5*1e-2*ST+3*1e-2*TT+1.5*CT-0.5*CTT
    n+=1
    
plt.figure(7)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [7]=Señal de salida para señal sinusoidal recortada al 75% de su amplitud")   
plt.plot(tt,Y4)

plt.figure(8)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [8]=Señal de salida para sinusoidal recortada al 75% de su amplitud con la sinusoidal")   
plt.plot(tt,Y4)
plt.plot(tt,H)    

n=0
while n< N:
    PT=xx5[n]
    ST=xx5[n-1] if n-1>= 0 else 0
    TT=xx5[n-2] if n-2>= 0 else 0
    CT=Y5[n-1] if n-1>= 0 else 0
    CTT=Y5[n-2] if n-2>= 0 else 0
    Y5[n]=3*1e-2*PT+5*1e-2*ST+3*1e-2*TT+1.5*CT-0.5*CTT
    n+=1

plt.figure(9)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [9]=Señal de salida para señal señal cuadrada de 4KHz")   
plt.plot(tt,Y5)

plt.figure(10)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [10]=Señal de salida para señal cuadrada de 4KHz ploteada con la señal cuadrada de 4KHz")   
plt.plot(tt,Y5)
plt.plot(tt,xx5)

n=0
while n< N:
    PT=xx4[n]
    ST=xx4[n-1] if n-1>= 0 else 0
    TT=xx4[n-2] if n-2>= 0 else 0
    CT=Y6[n-1] if n-1>= 0 else 0
    CTT=Y6[n-2] if n-2>= 0 else 0
    Y6[n]=3*1e-2*PT+5*1e-2*ST+3*1e-2*TT+1.5*CT-0.5*CTT
    n+=1
    
plt.figure(11)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [11]=Señal de salida para un pulso rectangular de 10ms")   
plt.plot(tt,Y6)

plt.figure(12)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [12]=Señal de salida para un pulso rectangular de 10ms ploteado con el pulso")   
plt.plot(tt,Y6)
plt.plot(tt,xx4)

##respuestas al impulso:
n=0
while n< N:
    PT=delta[n]
    ST=delta[n-1] if n-1>= 0 else 0
    TT=delta[n-2] if n-2>= 0 else 0
    CT=YDelta[n-1] if n-1>= 0 else 0
    CTT=YDelta[n-2]if n-2>= 0 else 0
    YDelta[n]=3*1e-2*PT+5*1e-2*ST+3*1e-2*TT+1.5*CT-0.5*CTT
    n+=1
xxcon1=np.convolve(xx, YDelta,'full')
Tcon1=np.arange(len(xxcon1))/fs
plt.figure(13)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [13]=Señal de salida para el impuslo de una sinoideal")   
plt.plot(Tcon1,xxcon1)
xxcon2=np.convolve(XXmod, YDelta,'full')
plt.figure(14)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [14]=Señal de salida para el impuslo de una sinoideal modulada") 
plt.plot(Tcon1,xxcon2)
xxcon3=np.convolve(xx4, YDelta,'full')
plt.figure(15)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [15]=Señal de salida para el impuslo de un pulso cuadrado") 
plt.plot(Tcon1,xxcon3)
xxcon4=np.convolve(xx5, YDelta,'full')
plt.figure(16)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [16]=Señal de salida para el impuslo de una señal cuadrada") 
plt.plot(Tcon1,xxcon4)
plt.figure(17)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [16]=Respuesta al impulso del sistema") 
Timp=np.arange(len(YDelta))/fs
plt.stem(Timp,YDelta)
##Ejercicio 2

n=0
while n< N:
    PT=delta[n]
    ST=delta[n-10] if n-10>= 0 else 0
    P2Y0[n]=PT+3*ST
    n+=1
plt.figure(18)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [17]=Señal de salida para la segunda ecuacion")   
Timp2=np.arange(len(P2Y0))/fs
plt.plot(Timp2,P2Y0)


n=0
while n< N:
    PT=delta[n]
    ST=P2Y1[n-10] if n-10>= 0 else 0
    P2Y1[n]=PT+3*ST
    n+=1
plt.figure(19)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [19]=Señal de salida para la tercera ecuacion")   
Timpr2=np.arange(len(P2Y1 ))/fs
plt.plot(Timpr2,P2Y1)

n=0
while n< N:
    PT=xx[n]
    ST=xx[n-10] if n-10>= 0 else 0
    P2Y2[n]=PT+3*ST
    n+=1
plt.figure(20)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [20]=Señal de salida para la segunda ecuacion")   
Timp3=np.arange(len(P2Y2))/fs
plt.plot(Timp3,P2Y2)


n=0
while n<u:
    PT=x2x[n]
    ST=P2Y3[n-10] if n-10>= 0 else 0
    P2Y3[n]=PT+3*ST
    n+=1
plt.figure(21)
plt.xlabel("tiempo [s]")
plt.ylabel("Amplitud [V]")
plt.title("Figura [21]=Señal de salida para la tercera ecuacion")   
Timpr4=np.arange(u)/fs
plt.plot(Timpr4,P2Y3)