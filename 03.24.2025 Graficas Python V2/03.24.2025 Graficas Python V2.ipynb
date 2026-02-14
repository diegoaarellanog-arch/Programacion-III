# -*- coding: utf-8 -*-
"""
Created on Sat Mar 15 18:36:11 2025

@author: ASUS
"""

# =============================================================================
# LIBRERIAS
# =============================================================================
import numpy as np
import matplotlib.pyplot as plot

# =============================================================================
# CLASES
# =============================================================================

class Graficar:        
    def s_temp(array): # Serie Temporal
        media = np.median(array)
        mediana = np.median(array)
        std = np.std(array)
        
        plot.plot(array, color = "thistle", alpha = 1)
        
        #lineas verticales media y mediana 
        plot.axhline(media  , color = "darkmagenta", label = f"media: {media:.2f}",linestyle="dotted")
        plot.axhline(mediana, color = "darkmagenta", label = f"mediana: {mediana:.2f}",linestyle="dashdot")
        
        #lineas verticales desviacion estandar
        plot.axhline(media + std,  color = "indigo", label = f"std+: {media+std:.2f}", linestyle = "dotted")
        plot.axhline(media - std,  color = "indigo", label = f"std-: {media-std:.2f}", linestyle = "dotted")
        
        plot.title("Serie Temporal")
        plot.xlabel("N datos")
        plot.ylabel("Valor")
        plot.legend()
        plot.show()

        
    def hist(array): # Histograma
        media = np.median(array)
        mediana = np.median(array)
        std = np.std(array)
        
        #histograma
        plot.hist(array, bins = 10,color = "thistle", alpha = 1)
        
        #lineas verticales media y mediana 
        plot.axvline(media  , color = "darkmagenta", label = f"media: {media:.2f}",linestyle="dotted")
        plot.axvline(mediana, color = "darkmagenta", label = f"mediana: {mediana:.2f}",linestyle="dashdot")
        
        #lineas verticales desviacion estandar
        plot.axvline(media + std,  color = "indigo", label = f"std+: {media+std:.2f}", linestyle = "dotted")
        plot.axvline(media - std,  color = "indigo", label = f"std-: {media-std:.2f}", linestyle = "dotted")

        plot.title("Histograma")
        plot.xlabel("Valor")
        plot.ylabel("Frecuencia")
        plot.legend()
        plot.show()
        
    def cja_big(array): # Cajas y Bigotes
        media = np.median(array)
        #mediana = np.median(array)
        std = np.std(array)
        
        flierprops = dict(marker='o', markeredgecolor='darkmagenta', markersize=8, alpha=0.7)
        
        caja = plot.boxplot(array, showfliers = True, patch_artist = True, flierprops = flierprops)
        print(caja.keys())  
        
        # Agregar líneas para la media y desviación estándar
        #plot.axhline(media, color='blue', linestyle='--', label=f'Media: {media:.2f}')
        plot.axhline(media + std, color='darkmagenta', linestyle=':', label=f'media+std: {media + std:.2f}')
        plot.axhline(media - std, color='darkmagenta', linestyle=':', label=f'media-std: {media - std:.2f}')
        #plot.axhline(mediana, color='green', linestyle='-', label=f'Mediana: {mediana:.2f}')
        
        # Mostrar leyenda
        plot.legend()
        
        caja['boxes'][0].set_facecolor("thistle")
        caja['boxes'][0].set_edgecolor("darkmagenta")
        caja['whiskers'][1].set_color("darkmagenta")
        caja['whiskers'][0].set_color("darkmagenta")
        caja['caps'][1].set_color("darkmagenta")
        caja['caps'][0].set_color("darkmagenta")
        caja['medians'][0].set_color("darkmagenta")
        
        plot.title("Cajas y Bigotes")
        plot.xlabel("Serie de Datos")
        plot.ylabel("Valor")
        plot.legend()
        plot.show()
        
    def FFT(array): #Transformada rapida de Furier

        # Genera una señal FFT a partir de los datos dados
        FFT_señal = np.fft.fft(array)
        # Normaliza la señal de 0 a 1 usando la magnitud mas alta de la señal como referencia
        FFT_señal = FFT_señal / np.abs(FFT_señal).max()
        # Centra la señal 
        FFT_señal = np.fft.fftshift(FFT_señal)
        # Genera frecuencias para la señal trabajada
        frecuencias = np.fft.fftfreq(len(array),1)
        # Centra las frecuencias
        frecuencias = np.fft.fftshift(frecuencias)
    
        plot.plot(frecuencias, np.abs(FFT_señal), color = "thistle", label = 'FFT Señal')
        #plot.plot(array)
        
        plot.title("Transformada Rapida de Furier")
        plot.xlabel("Frecuencia")
        plot.ylabel("Valor")
        plot.legend()
        

        plot.show()

# ========================================================================= ====
# MAIN        
# =============================================================================
"""
// Alternativa para numeros enteros aleatorios
rng = np.random.default_rng()
array = rng.integers(low = 0, high = 1000, size = 1000, endpoint = True) 
"""
rng = np.random.default_rng() #rng = instancia de random generator 
array = rng.normal(loc = 50, scale = 30, size = 1000) #genera muestras aleatorias de una distribucion normal Gaussiana
Graficar.hist(array)
Graficar.s_temp(array)
Graficar.cja_big(array)
Graficar.FFT(array)

#print(array)