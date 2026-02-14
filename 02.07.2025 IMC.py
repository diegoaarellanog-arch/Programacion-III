# -*- coding: utf-8 -*-
"""
Created on Thu Feb 13 18:11:50 2025

@author: ASUS
"""

#%reset

### DEFINICION DE CLASE ###
class Personas:
    def __init__(self, nombre):
        self.nombre = nombre
        self.edad = 0
        self.altura = 0.0
        self.peso = float
        self.RH = ""
        self.genero = ""
        self.profesion = ""
        self.ocupacion = ""
        print(f"Se creó el objeto de la clase Personas con el nombre {self.nombre}")
  #Metodos extras
  
    def asignarEdad(self,edad):
        self.edad = edad
        print(f"{self.nombre} tiene {self.edad} años")
        
    def asignarAltura(self,altura):
        self.altura = altura
        print(f"{self.nombre} mide {self.altura}m")

    def asignarPeso(self,peso):
        self.peso = peso
        print(f"{self.nombre} pesa {self.peso}kg")

    def asignarRH(self,RH):
        self.RH = RH
        print(f"{self.nombre} tiene sangre tipo {self.RH}")

    def asignarGenero(self,Genero):
        self.Genero = Genero
        print(f"{self.nombre} es {self.Genero}")

    def asignarProfesion(self,Profesion):
        self.Profesion = Profesion
        print(f"{self.nombre} es {self.Profesion}")        
    
    def asignarOcupacion(self,Ocupacion):
        self.Ocupacion = Ocupacion
        print(f"{self.nombre} es {self.Ocupacion}")
        
    def definirIMC(self):
        return self.peso / (self.altura * self.altura)
        print(f"IMC es {self.IMC}")
  
### MAIN ### 
persona1 = Personas("Diego Arellano")
persona1.asignarAltura(1.75)
persona1.asignarPeso(75)