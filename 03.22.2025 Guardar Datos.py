# -*- coding: utf-8 -*-
"""
Created on Thu Mar 27 19:14:36 2025

@author: ASUS
"""

# =============================================================================
# LIBRERIAS 
# =============================================================================
import numpy as np
from itertools import product

# =============================================================================
# CLASES 
# =============================================================================

class GuardarDatos():
  def __init__(self, registros, columnas):
    self.registros = registros
    self.columnas = columnas
    self.datos = np.zeros((registros,columnas)) # Matriz de ceros 
    
  def agregarDatos(self, dato,indice):
    try:
      valores = [float(valor) for valor in dato.split(",")] # Separa valores en un arreglo
      if len(valores) == self.columnas: # Si hay 3 columnas
        self.datos[indice,:] = valores # Guarda toda la fila
      else:
        print(f"Error: se esperaban {self.columnas} columnas pero se recibieron {len(valores)}")
    except (ValueError, IndexError) as e:
      print(f"Error al procesar los datos '{dato}:{e}'")
  def exportarDatos(self):
    return self.datos

# =============================================================================
# MAIN
# =============================================================================

size = 9
datos = np.random.normal(loc=50, scale=20, size=(size, 3))  # Generar matriz de datos

datos_guardados = GuardarDatos(size, 3)
'''
# Guardar cada fila correctamente desde una matriz 
for idx in range(size):
    texto = ",".join(map(str, datos[idx, :]))  # Convertir solo la fila idx a texto
    datos_guardados.agregarDatos(texto, idx)
'''
# Guardar cada fila correctamente desde una cadena de texto
texto = ",".join(map(str, datos.flatten()))
valores
datos_entrada = np.zeros((size,3))

for i, j, k in product(range(size), range(3), range(size * 3)):
    print(f"{k}.{i}.{j}")
    #datos_entrada[]
#i = 0
#for idx in range(len(datos)):
#    if i < 3:
        


# Mostrar datos almacenados
#print(datos_guardados.exportarDatos())