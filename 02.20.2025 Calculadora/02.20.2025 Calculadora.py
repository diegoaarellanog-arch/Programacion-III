# -*- coding: utf-8 -*-
"""
Created on Thu Feb 20 18:35:22 2025

@author: ASUS
"""
import math

class Calculadora:
    def __init__(self):
        self.numeros = []
        self.resultado = 0.0
        self.n = 0.0
        self.idOperaciones = 0.0
        self.operaciones = ["Division", "Multiplicacion", "Resta", "Suma", "Coseno", "Seno", "Tangente", "Potencia", "Raiz", "Exponencial"]
        
    def MenuPrincipal(self):
        print("\n\t\tCALCULADORA\t\t\n\nMenu:\n")
        for i, item in enumerate(self.operaciones,start = 1): #enumerate() enumera los numeros automaticamente
            print(f"\t{i}.\t{item}")
            
        self.idOperaciones = int(input("\nIngrese el valor numero de la operacion a realizar (Ej: 1, 2, 3) >> "))
        
    def Division(self):
        self.numeros.clear()
        self.numeros.append(float(input("Ingrese el numerador de la division >> ")))
        self.numeros.append(float(input("Ingrese el divisor de la division >> ")))
        
        if self.numeros[1] == 0:
            self.resultado = "Indeterminado"
        else:
            self.resultado = self.numeros[0] / self.numeros[1]

    def Multiplicacion(self):
        self.n = int(input("Ingrese la cantidad de numeros a multiplicar >> "))
        self.numeros.clear()
        
        for i in range(self.n):
            self.numeros.append(float(input(f"Ingrese el valor #{i + 1} a multiplicar >> ")))
            
            if i > 0:
                self.resultado = self.numeros[i] * self.resultado                   
            else:
                self.resultado = self.numeros[i]    
        
    def Resta(self):
        self.n = int(input("Ingrese la cantidad de numeros a restar >> "))
        self.numeros.clear()
        
        for i in range(self.n):
            self.numeros.append(float(input(f"Ingrese el valor #{i + 1} a restar >> ")))
            
            if i > 0:
                self.resultado = self.resultado - self.numeros[i]                    
            else:
                self.resultado = self.numeros[i]
        
    def Suma(self):
        self.n = int(input("Ingrese la cantidad de numeros a sumar >> "))
        self.numeros.clear()
        
        for i in range(self.n):
            self.numeros.append(float(input(f"Ingrese el valor #{i + 1} a sumar>> ")))
            
            if i > 0:
                self.resultado = self.numeros[i] + self.resultado                   
            else:
                self.resultado = self.numeros[i]
        
    def Coseno(self):
        self.resultado = round(math.cos(math.radians(float(input("Ingrese en grados el numero a operar >> ")))),10)  
        
    def Seno(self):
        self.resultado = round(math.sin(math.radians(float(input("Ingrese en grados el numero a operar >> ")))),10)
        
    def Tangente(self):
        self.resultado = int(input("Ingrese en grados el numero a operar >> "))
        
        if self.resultado == 90 or self.resultado == 270:
            self.resultado = "Indeterminado"
        else:
            self.resultado = round(math.tan(math.radians(self.resultado)),10)
        
    def Potencia(self):
        self.numeros.clear()
        self.numeros.append(float(input("Ingrese el numero base de la potencia >> ")))
        self.numeros.append(float(input("Ingrese el numero exponente de la potencia >> ")))
        
        if self.numeros[0] == 0 and self.numeros[1] < 0:
            self.resultado = "Indeterminado"
        elif self.numeros[0] < 0 and self.numeros[1] % 1 != 0:
            self.resultado = "Indeterminado"    
        else:
            self.resultado = self.numeros[0] ** self.numeros[1]
    
    def Raiz(self):
        self.numeros.clear()
        self.numeros.append(float(input("Ingrese el numero radicando de la raiz >> ")))
        self.numeros.append(float(input("Ingrese el indice de la raiz >> ")))
        
        if self.numeros[0] == 0 and self.numeros[1] < 0:
            self.resultado = "Indeterminado"
        else:
            self.resultado = self.numeros[0] ** (1 / self.numeros[1])
            
    def Exponencial(self):
        self.numeros.clear()
        self.numeros.append(float(input("Ingrese el numero exponente de la exponencial >> ")))
        
        self.resultado = math.e ** self.numeros[0]
        
objeto1 = Calculadora()
ciclo = True

while(ciclo):
    objeto1.MenuPrincipal()
    
    if objeto1.idOperaciones == 1:
        objeto1.Division()
    elif objeto1.idOperaciones == 2:
        objeto1.Multiplicacion()
    elif objeto1.idOperaciones == 3:
        objeto1.Resta()
    elif objeto1.idOperaciones == 4:
        objeto1.Suma()
    elif objeto1.idOperaciones == 5:
        objeto1.Coseno()
    elif objeto1.idOperaciones == 6:
        objeto1.Seno()
    elif objeto1.idOperaciones == 7:
        objeto1.Tangente()
    elif objeto1.idOperaciones == 8:
        objeto1.Potencia()
    elif objeto1.idOperaciones == 9:
        objeto1.Raiz()
    elif objeto1.idOperaciones == 10:
        objeto1.Exponencial()
        
    print(f"\nEl resultado de su operacion es: {objeto1.resultado}")
    if input("\nIngrese cualquier valor para hacer otra operacion o ingrese 'N' para no seguir operando>> ").upper() == "N":
        ciclo = False
    