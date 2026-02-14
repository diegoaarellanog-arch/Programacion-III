# -*- coding: utf-8 -*-
"""
Created on Mon Mar 24 17:05:21 2025

@author: ASUS
"""

import numpy as np
import matplotlib.pyplot as plt

#crear señal para hacer fft

Fs=10000
Ts=1/Fs
f=10
t=np.arange(-2*(1/f),2*(1/f), Ts)
señal1=np.sin(2*np.pi*f*t)
señal2=np.sin(2*np.pi*5*f*t)
señal3=np.sin(2*np.pi*25*f*t)*np.exp(-3*t)
señal=señal1+señal2+señal3+5

señal=np.random.normal(loc=50, scale=20,size=4000)

t.shape

#graficar señal en el tiempo
plt.plot (t,señal)
plt.title('Señal en el tiempo')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')
plt.grid(True)

#hace fft
fft_señal=np.fft.fft(señal)



#normalizar fft
fft_normalizada=fft_señal/np.abs(fft_señal).max()
plt.plot(fft_normalizada)

#fft central
fft_celtral=np.fft.fftshift(fft_normalizada)
plt.plot(fft_celtral)

#crear frecuencias
frecuencias=np.fft.fftfreq(len(señal),Ts)
frecuencias_centradas=np.fft.fftshift(frecuencias)
plt.plot(frecuencias_centradas,np.abs(fft_celtral))
plt.xlim(-50*f,50*f)

plt.plot(fft_señal)
plt.show()