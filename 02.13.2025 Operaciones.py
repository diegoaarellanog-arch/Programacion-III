# -*- coding: utf-8 -*-
"""
Created on Thu Feb 13 18:48:29 2025

@author: ASUS
"""

class Estadisticas: 
    def __init__(self, numeros): #Metodo constructor 
        self.datos = numeros
        
    def calcularMedia(self):
        media = sum(self.datos)/len(self.datos)
        #sum() suma todos los datos de un arreglo
        #len() calcula el tamaño de los arreglos
        print(f"el promedio de los numeros es {media}")
        return media
    
    def calcularMax(self):
        maximo = max(self.datos)
        #max() calcula el valor minimo de un arreglo
        print(f"el maximo de los numeros es {maximo}")
        return maximo
    
    def calcularMin(self):
        minimo = min(self.datos)
        #min() calcula el valor minimo de un arreglo
        print(f"el minimo de los numeros es {minimo}")
        return minimo
    
est = Estadisticas([10, 20, 30, 40, 50, 60])
resultado1 = est.calcularMedia()
resultado2 = est.calcularMax()
resultado3 = est.calcularMin()