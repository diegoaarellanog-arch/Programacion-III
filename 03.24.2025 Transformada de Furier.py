# -*- coding: utf-8 -*-
"""
Created on Mon Mar 24 18:27:07 2025

@author: ASUS
"""

import numpy as np
import matplotlib.pyplot as plot

# Señal a partir de datos aleatorios

Señal = np.random.normal(loc = 50, scale = 20, size = 4000)

# Genera una señal FFT
FFT_señal = np.fft.fft(Señal)
# Normaliza la señal de 0 a 1 usando la magnitud mas alta de la señal como referencia
FFT_señal = FFT_señal / np.abs(FFT_señal).max()
# Centra la señal 
FFT_señal = np.fft.fftshift(FFT_señal)
# Genera frecuencias para la señal trabajada
frecuencias = np.fft.fftfreq(len(Señal),1)
# Centra las frecuencias
frecuencias = np.fft.fftshift(frecuencias)

plot.plot(frecuencias, np.abs(FFT_señal), alpha = 0.5, color = 'b')
#plot.plot(Señal)
plot.show()