# -*- coding: utf-8 -*-
"""
Created on Thu Apr  3 12:21:45 2025

@author: ASUS
"""

# =============================================================================
# LIBRERIAS
# =============================================================================
import numpy as np
import re

# =============================================================================
# CLASES 
# =============================================================================
class GuardarDatos():
  def __init__(self, columnas):
    self.registros = 1
    self.columnas = columnas
    self.datos_np = np.zeros((self.registros,columnas)) # Matriz de ceros 
    
  def guardar_datos(self, datos_entrada):
      # Paso 1: decodificar todos los bytes
      datos_str = ''.join(b.decode('utf-8') for b in datos_entrada)
      
      # Paso 2: extraer todos los números con regex
      numeros = re.findall(r'-?\d+\.\d+', datos_str)
      
      # Paso 3: convertir a float y a ndarray
      self.datos_np = np.array([float(num) for num in numeros])
      
      # Paso 4: identificar valores faltantes
      faltantes = len(self.datos_np) % self.columnas
      if faltantes != 0:
          self.datos_np = np.append(self.datos_np, [0] * (self.columnas - faltantes))  # Rellena de ceros si no es múltiplo de self.columnas
          
      # Paso 5: dar forma (n, columnas)
      self.datos_np = self.datos_np.reshape(-1, self.columnas)
      
      # Paso 6: referenciar cantidad de registros
      self.registros = len(self.datos_np)
      
      
      texto = "Datos guardados:\n" + np.array2string(self.datos_np, precision=4, separator=', ') + f"\n\n{self.registros} registros recibidos"
      
      return texto, self.datos_np
      """ 
      index = []
      for idx in range(self.registros):
          index.append(idx)
          txt = ",".join(str(x) for x in datos_np[idx, :])  # Convertir solo la fila idx a texto
          print(txt)
      """
      
      """
      try:
          valores = [float(valor) for valor in dato.split(",")] # Separa valores en un arreglo
          if len(valores) == self.columnas: # Si hay 3 columnas
          self.datos[indice,:] = valores # Guarda toda la fila
      else:
          print(f"Error: se esperaban {self.columnas} columnas pero se recibieron {len(valores)}")
          except (ValueError, IndexError) as e:
          print(f"Error al procesar los datos '{dato}:{e}'")
          
      """
  def exportar_datos(self):
      return self.datos_np
      