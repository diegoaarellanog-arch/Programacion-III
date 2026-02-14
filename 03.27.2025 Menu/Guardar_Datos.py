# -*- coding: utf-8 -*-
"""
Created on Thu Apr  3 12:21:45 2025

@author: ASUS
"""

# =============================================================================
# LIBRERIAS
# =============================================================================
import numpy as np

# =============================================================================
# CLASES 
# =============================================================================
class GuardarDatos():
    def __init__(self, registros, columnas):
      self.registros = registros
      self.columnas = columnas
      self.datos = np.zeros((registros,columnas)) # Matriz de ceros 
      
    def guardar_datos(self, dato,indice):
      try:
        valores = [float(valor) for valor in dato.split(",")] # Separa valores en un arreglo
        if len(valores) == self.columnas: # Si hay 3 columnas
          self.datos[indice,:] = valores # Guarda toda la fila
        else:
          print(f"Error: se esperaban {self.columnas} columnas pero se recibieron {len(valores)}")
      except (ValueError, IndexError) as e:
          print(f"Error al procesar los datos '{dato}:{e}'")
      
    def exportar_datos(self):
        return self.datos