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
    #@staticmethod
    def graficar_serie_temporal(array, titulo = "Serie Temporal", labelx = "N datos", labely = "Valor"): # Serie Temporal
        fig, ax = plot.subplots()
        media = np.median(array)
        mediana = np.median(array)
        std = np.std(array)
        
        ax.plot(array, color="thistle", alpha=1)
        
        # Líneas horizontales media y mediana
        ax.axhline(media, color="darkmagenta", label=f"media: {media:.2f}", linestyle="dotted")
        ax.axhline(mediana, color="darkmagenta", label=f"mediana: {mediana:.2f}", linestyle="dashdot")
        
        # Líneas desviación estándar
        ax.axhline(media + std, color="indigo", label=f"std+: {media+std:.2f}", linestyle="dotted")
        ax.axhline(media - std, color="indigo", label=f"std-: {media-std:.2f}", linestyle="dotted")
        
        ax.set_title(titulo)
        ax.set_xlabel(labelx)
        ax.set_ylabel(labely)
        ax.legend()
        
        return fig
    
    def graficar_histograma(array,  titulo = "Histograma", labelx = "N datos", labely = "Valor"): # Histograma
        fig, ax = plot.subplots()
        
        media = np.median(array)
        mediana = np.median(array)
        std = np.std(array)
        
        ax.hist(array, bins=10, color="thistle", alpha=1)
        
        # Líneas verticales media y mediana
        ax.axvline(media, color="darkmagenta", label=f"media: {media:.2f}", linestyle="dotted")
        ax.axvline(mediana, color="darkmagenta", label=f"mediana: {mediana:.2f}", linestyle="dashdot")
        
        # Líneas desviación estándar
        ax.axvline(media + std, color="indigo", label=f"std+: {media+std:.2f}", linestyle="dotted")
        ax.axvline(media - std, color="indigo", label=f"std-: {media-std:.2f}", linestyle="dotted")
        
        ax.set_title(titulo)
        ax.set_xlabel(labelx)
        ax.set_ylabel(labely)
        ax.legend()
        
        return fig
        
    def graficar_cajas_y_bigotes(array,  titulo = "Cajas y Bigotes", labelx = "N datos", labely = "Valor"): # Cajas y Bigotes
        fig, ax = plot.subplots()
       
        media = np.median(array)
        std = np.std(array)
        
        flierprops = dict(marker='o', markeredgecolor='darkmagenta', markersize=8, alpha=0.7)
        
        caja = ax.boxplot(array, showfliers=True, patch_artist=True, flierprops=flierprops)
        
        # Personalizar el boxplot
        caja['boxes'][0].set_facecolor("thistle")
        caja['boxes'][0].set_edgecolor("darkmagenta")
        caja['whiskers'][0].set_color("darkmagenta")
        caja['whiskers'][1].set_color("darkmagenta")
        caja['caps'][0].set_color("darkmagenta")
        caja['caps'][1].set_color("darkmagenta")
        caja['medians'][0].set_color("darkmagenta")
        
        # Líneas horizontales de desviación estándar
        ax.axhline(media + std, color='darkmagenta', linestyle=':', label=f'media+std: {media + std:.2f}')
        ax.axhline(media - std, color='darkmagenta', linestyle=':', label=f'media-std: {media - std:.2f}')
        
        ax.set_title(titulo)
        ax.set_xlabel(labelx)
        ax.set_ylabel(labely)
        ax.legend()
        
        return fig
        
    def graficar_FFT(array,  titulo = "Transformada Rápida de Fourier", labelx = "N datos", labely = "Valor"): #Transformada rapida de Furier
        fig, ax = plot.subplots()
       
        # Señal FFT
        FFT_señal = np.fft.fft(array)
        FFT_señal = FFT_señal / np.abs(FFT_señal).max()  # Normalizar
        FFT_señal = np.fft.fftshift(FFT_señal)           # Centrar
        
        frecuencias = np.fft.fftfreq(len(array), 1)
        frecuencias = np.fft.fftshift(frecuencias)       # Centrar frecuencias
        
        ax.plot(frecuencias, np.abs(FFT_señal), color="thistle", label='FFT Señal')
        
        ax.set_title(titulo)
        ax.set_xlabel(labelx)
        ax.set_ylabel(labely)
        ax.legend()
        
        return fig        