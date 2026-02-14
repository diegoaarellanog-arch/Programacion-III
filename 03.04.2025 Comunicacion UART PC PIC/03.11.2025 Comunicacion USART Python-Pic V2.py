# -*- coding: utf-8 -*-
"""
Created on Tue Mar 11 23:10:33 2025

@author: ASUS
"""

import serial
import serial.tools.list_ports

class ComunicacionUART:
    def __init__(self):
        self.baudrate = 0
        self.port = 0
        self.nombre = ""
        self.periferico = ""
        self.tiempo_muestreo = 0.0
        self.N_datos = 0
        self.descripcion = ""
        
    def conectar_periferico(self, puerto, bauds):
        port_list = serial.tools.list_ports.comports() #enlista los puertos disponibles
        
        if 0 <= puerto < len(port_list): #verifia que el puerto a usar sea un puerto disponible
            try:
                #conecta el periferico y guarda sus datos
                self.periferico = serial.Serial(port = port_list[puerto].device, baudrate = bauds,  bytesize = 8, parity = 'N', stopbits = 1, timeout = 1)
                self.nombre = port_list[puerto].device
                self.bauds = bauds
                self.descripcion = port_list[puerto].description
                print(f"El Puerto {puerto} se ha abierto:\n\tPeriferico:\t\t\t\t\t{self.nombre} - {self.descripcion}\n\tBaudios:\t\t\t\t\t{self.bauds}\n\tTamaño byte:\t\t\t\t\t8\n\tParidad:\t\t\t\t\tN\n\tBit de parada:\t\t\t\t1\n\tTiempo maximo de muestreo:\t1s")
                input("Presione enter para continuar")
            except serial.SerialException as error:
                print(f"Error al conectar: {error}")
                input("Presione enter para continuar")
        else:
            input(f"No hay ningun puerto activo enlistado en el numero {puerto} \nPresione enter para continuar")
       
    def desconectar_periferico(self):
        try:
            self.periferico.close()
            input(f"\nEl Puerto {self.nombre} se ha cerrado. Presione enter para continuar")
            self.baudrate = 0
            self.port = 0
            self.nombre = ""
            self.periferico = ""
            self.tiempo_muestreo = 0.0
            self.N_datos = 0
            self.descripcion = ""
        except AttributeError:
            input("\nNo hay puerto conectado. Presione enter para continuar")
                
    def enlistar_puertos(self):
        port_list = serial.tools.list_ports.comports() #enlista los puertos disponibles en un objeto iterable
        
        if port_list == []:
            input("\nNo hay dispositivos disponibles. Presione enter para continuar")
        else:
            print("\nDispositivos disponibles: ")
            for i, port in enumerate(port_list, start = 0):
                print(f"Puerto {i}: {port.device} - {port.description}") #enlista los puertos disponibles en la consola
            input("\nPresione enter para continuar")    
                
    def recibir_datos(self):
        datos = []
        
        try:
            if self.periferico.in_waiting > 0:  # Si hay datos en el buffer
                data_bytes = self.periferico.read(self.periferico.in_waiting)  # Leer todo el buffer disponible
                
                partes = data_bytes.split(b'\n')  # Dividir el mensaje por saltos de línea
                
                for parte in partes:
                    if parte:  # Evita agregar elementos vacíos
                        datos.append(parte)                    
                     
                ##data = self.periferico.readline().decode('utf-8').strip()
                #data = self.periferico.read(100)  # Leer 100 bytes
                ##data = self.periferico.read(20).decode('utf-8', errors='ignore')
                
                #data_bytes = b"".join(datos)

                #print(f"Dato recibido en hexadecimal: {data_bytes.hex()}")
                #print(f"Dato recibido en decimal: {int.from_bytes(data_bytes, 'big')}")
                print(f"\nDato recibido en ASCII: \n{data_bytes.decode('utf-8', errors='ignore')}")
                print(f"Dato recibido en bytes: \n{datos}")
                
                return datos
            
            else:
                input("Sin datos que leer. Presione enter para continuar")
                return []
            
        except AttributeError as e:
            input(f"\n{e}\nNo hay puerto conectado. Presione enter para continuar")
            
            return []
        
            
    def enviar_datos(self):
        try:
            if self.periferico.is_open: 
                self.tiempo_muestreo = int(input("Ingrese el tiempo de muestreo a usar en ms >> "))
                self.N_datos = int(input("Ingrese la cantidad de datos a recibir >> "))
                self.periferico.write(f"S{self.tiempo_muestreo}.{self.N_datos}\n".encode('utf-8'))
        except AttributeError:
            input("\nNo hay puerto conectado. Presione enter para continuar")

                
# =============================================================================
# MAIN
# =============================================================================

# Inicializacion de variables
UART = ComunicacionUART()
metodos = [nombre for nombre, valor in ComunicacionUART.__dict__.items() 
           if callable(valor) and not nombre.startswith('_')]
bucle = True
opcion_menu = ""
datos = []

# Ciclo infinito
while(bucle):
    # Imprime el menu
    print("\n**** Comunicacion serial PC - PIC **** \n")
    for idx, metodo in enumerate(metodos, 1):
        print(f"{idx}. {metodo}")
    print(f"{1 + idx}. finalizar_programa")
    
    opcion_menu = input("\nIngrese el valor numerico de la accion que desea realizar >> ")

    if opcion_menu == "1":
        try:
            puerto = int(input("Ingrese el numero de puerto a usar >> "))
            bauds = int(input("Ingrese la velocidad de comunicacion en baudios a usar (9600 es un valor standard para PICs) >> "))
            UART.conectar_periferico(puerto, bauds)
        except ValueError as e:
            input(f"{e}\nError ingresando los datos, porfavor vuelva a intentarlo. Presione enter para continuar")
        
    elif opcion_menu == "2":
        UART.desconectar_periferico()
    elif opcion_menu == "3":
        UART.enlistar_puertos()
    elif opcion_menu == "4":
        datos = UART.recibir_datos()
        datos = []
    elif opcion_menu == "5":
        UART.enviar_datos()
    elif opcion_menu == "6":
        UART.desconectar_periferico()
        bucle = False
        print("Programa terminado...")