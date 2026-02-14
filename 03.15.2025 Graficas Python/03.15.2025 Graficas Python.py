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
    def serie_temporal(array):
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

        
    def histograma(array):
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
        
    def cajas_y_bigotes(array):
        #media = np.median(array)
        #mediana = np.median(array)
        #std = np.std(array)
        
        plot.boxplot(array, showfliers = True)
     
        #bp = plot.boxplot(array)
       # plot.setp(bp['fliers'], color='yellow', label = f"std-: {media-std:.2f}")
        
        plot.title("Cajas y Bigotes")
        plot.xlabel("Serie de Datos")
        plot.ylabel("Valor")
        plot.legend()
        plot.show()
    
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
Graficar.histograma(array)
Graficar.serie_temporal(array)
Graficar.cajas_y_bigotes(array)

print(array)