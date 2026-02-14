# -*- coding: utf-8 -*-
"""
Created on Thu Feb 13 19:14:27 2025

@author: ASUS
"""

class Factura_Electronica:
    def __init__(self, precios): #Metodo Constructor
        self.precios = precios
        
    def imprimirRecibo(self):
        total = float(sum(self.precios))
        
        if len(self.precios) <= 5:
            descuento = 0.02
        elif len(self.precios) < 11:
            descuento = 0.05
        elif len(self.precios) < 21:
            descuento = 0.10
        elif len(self.precios) > 20:
            descuento = 0.15
            
        descontado = total - total * descuento
        IVA = descontado * 0.19
        
        print(f"Valor total de la factura:\t{total} COP\nValor del descuento:\t\t{descuento * total} COP ({descuento * 100}%)")
        print(f"Valor total - descuento:\t{descontado} COP\n\nIVA:\t\t\t\t\t\t{IVA} COP")
        print("____________________________________________________________")
        print(f"Total a pagar:\t\t\t\t{descontado + IVA} COP")
        return
                
factura = Factura_Electronica([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21])
factura.imprimirRecibo()
