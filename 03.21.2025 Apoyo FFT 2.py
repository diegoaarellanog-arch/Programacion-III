# -*- coding: utf-8 -*-
"""
Created on Mon Mar 24 17:18:41 2025

@author: ASUS
"""

import numpy as np
import matplotlib.pyplot as plt

class Graficar():
    def __init__(self, datos, muestreo):
        self.datos=datos
        self.Ts=muestreo

    def graficarFFT(self):
        #hace fft
        fft_datos=np.fft.fft(self.datos)
        #normalizar fft
        fft_normalizada=fft_datos/np.abs(fft_datos).max()
        #fft central
        fft_celtral=np.fft.fftshift(fft_normalizada)
        #crear frecuencias
        frecuencias=np.fft.fftfreq(len(self.datos),self.Ts)
        frecuencias_centradas=np.fft.fftshift(frecuencias)
        #plt.show()
        plt.plot(frecuencias_centradas,np.abs(fft_celtral))
        plt.show()
    
datosRandom=np.random.normal(loc=50, scale=20,size=4000)
graficador=Graficar(datosRandom, 0.5)
graficador.graficarFFT()
