# -*- coding: utf-8 -*-
"""
Created on Tue Mar  4 03:49:27 2025

@author: ASUS
"""

import serial
import serial.tools.list_ports

# =============================================================================
# CLASES    
# =============================================================================

class ComunicacionUSART:
    def __init__(self):
        self.menu = [ #Enlista las opciones del menu
            "Conectar periferico",
            "Enviar datos",
            "Recibir datos",
            "Finalizar programa"
            ]
        self.baudrate = 0
        self.port = 0
        self.nombre = ""
        self.periferico = ""
        self.tiempo_muestreo = 0
        self.N_datos = 0
        
    def Menu(self):
        print("\n**** Comunicacion serial PC - PIC **** \n")
        
        for i, item, in enumerate(self.menu, start = 1):
            print(f"{i}. {item}") #Imprime el menu
            
        return input("Ingrese el digito de la accion que desea realizar >> ") #devuelve un texto que idealmente es un numero del 1 al 4
        
    def ConectarPeriferico(self):
        if self.menu[0] == "Conectar periferico":
            port_list = serial.tools.list_ports.comports() #enlista los puertos disponibles en un objeto iterable
    
            if port_list == []:
                input("\nNo hay dispositivos disponibles. Presione enter para continuar")
            else:
                bucle = True
                while(bucle):
                    print("\nDispositivos disponibles: ")
                    for i, port in enumerate(port_list, start = 0):
                        print(f"Puerto {i}: {port.device} - {port.description}") #enlista los puertos disponibles en la consola
                        # Es lo mismo que escribir 
                        #   print(port[i].device, ports[i].description) 
                        #   siendo que i es la variable a iterar del ciclo for
                    
                    self.port = int(input("Ingrese el numero del puerto que desea utilizar >> "))
                    
                    if 0 <= self.port < len(port_list):
                        self.nombre = port_list[self.port].device
                        input(f"Se ha seleccionado el Puerto {self.port}: {self.nombre} - {port_list[self.port].description}. Presione enter para continuar")
                        
                        try:    
                            self.tiempo_muestreo = int(input("Ingrese la cantidad de segundos en los que desea realizar el muestreo >> ")) 
                            self.periferico = serial.Serial(self.nombre, baudrate = 9615,  bytesize = 8, parity = 'N', stopbits = 1, timeout = self.tiempo_muestreo)
                        except serial.SerialException as error:
                            print(f"Error al conectar: {error}")
                            input("Presione enter para continuar")
                        except ValueError as error:
                            print(f"Error al ingresar el tiempo de muestreo: {error}")
                            input("Presione enter para continuar")
                        else:
                            while(not self.periferico.is_open):
                                print("\n.")
                            input(f"El Puerto {self.nombre} se ha abierto. Presione enter para continuar")
                            self.menu[0] = "Desconectar periferico"
                            bucle = False
                    else:
                        input(f"No hay ningun puerto activo enlistado en el numero {self.port}. \nPresione enter para continuar")
        else:
            self.periferico.close()
            self.menu[0] = "Conectar periferico"
            input(f"\nEl Puerto {self.nombre} se ha cerrado. Presione enter para continuar")
 
    def EnviarDatos(self):
        try:
            self.N_datos = int(input("Ingrese la cantidad de datos a recibir >> "))
            for i in range(self.N_datos):
                self.periferico.write(bytes([i + 33]))
        except ValueError as error:
            print(f"Error al cantidad de datos a enviar: {error}")
            input("Presione enter para continuar")
        except AttributeError as error:
            print(f"Error al conectar: {error}")
            input("Presione enter para continuar")
    def RecibirDatos(self):
        try: 
            if self.periferico.in_waiting > 0:  # Si hay datos en el buffer
                #data = self.periferico.readline().decode('utf-8').strip()
                data = self.periferico.read(100)  # Leer 100 bytes
                ##data = self.periferico.read(20).decode('utf-8', errors='ignore')
                print(data)
                print(f"Dato recibido en hexadecimal: {data.hex()}")
                print(f"Dato recibido en decimal: {int.from_bytes(data, 'big')}")
                print(f"Dato recibido en ASCII: {data.decode('utf-8', errors='ignore')}")
            else:
                input("Sin datos que leer. Presione enter para continuar")
        except AttributeError as error:
            print(f"Error al conectar: {error}")
            input("Presione enter para continuar")
        
# =============================================================================
# CODIGO SECUENCIAL
# =============================================================================

bucle = True
USART = ComunicacionUSART()

while(bucle):
    opcion_menu = USART.Menu()
    
    if opcion_menu == "1":
        USART.ConectarPeriferico()
    elif opcion_menu == "2":
        USART.EnviarDatos()
    elif opcion_menu == "3":
        USART.RecibirDatos()
    elif opcion_menu == "4":
        if USART.menu[0] == "Desconectar periferico":
            USART.periferico.close()
            print(f"\nEl Puerto {USART.nombre} se ha cerrado.")
        
        print("Programa finalizado... ")
        bucle = False