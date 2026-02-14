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
        
    def conectar_periferico(self, puertoe, bauds):
        port_list = serial.tools.list_ports.comports() #enlista los puertos disponibles
        
        if port_list != []:
            for i, port in enumerate(port_list, start = 0):
                if puertoe == f"{port.device} - {port.description}":
                    puerto = i
                else:
                    puerto = -1
        else:
            puerto = -1
                
        if 0 <= puerto < len(port_list): #verifia que el puerto a usar sea un puerto disponible
            try:
                #conecta el periferico y guarda sus datos
                self.periferico = serial.Serial(port = port_list[puerto].device, baudrate = bauds,  bytesize = 8, parity = 'N', stopbits = 1, timeout = 1)
                self.nombre = port_list[puerto].device
                self.bauds = bauds
                self.descripcion = port_list[puerto].description
                
                mensaje = f"El Puerto {puertoe} se ha abierto:\n\tPeriferico:\t\t\t\t{self.nombre} - {self.descripcion}\n\tBaudios:\t\t\t\t{self.bauds}\n\tTamaño byte:\t\t\t\t8\n\tParidad:\t\t\t\tN\n\tBit de parada:\t\t\t\t1\n\tTiempo maximo de muestreo:\t\t\t\t1s"
                
            
            except serial.SerialException as error:
                mensaje = f"Error al conectar: {error}" 
        else:
            mensaje = "No hay ningun puerto disponible" 

        return mensaje 
    
    def desconectar_periferico(self):
        try:
            self.periferico.close()
            mensaje = f"El Puerto {self.nombre} se ha cerrado."
            self.baudrate = 0
            self.port = 0
            self.nombre = ""
            self.periferico = ""
            self.tiempo_muestreo = 0.0
            self.N_datos = 0
            self.descripcion = ""
        except AttributeError:
            mensaje = "No hay puerto conectado."
        
        return mensaje
                
    def enlistar_puertos(self):
        port_list = serial.tools.list_ports.comports() #enlista los puertos disponibles en un objeto iterable
        ports = []
        
        if port_list == []:
            mensaje = "No hay dispositivos disponibles."
        else:
            print("\nDispositivos disponibles: ")
            for i, port in enumerate(port_list, start = 0):
                print(f"Puerto {i}: {port.device} - {port.description}") #enlista los puertos disponibles en la consola
                ports.append(f"{port.device} - {port.description}")
            mensaje = "Puertos actualizados."
        return ports, mensaje
                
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
                mensaje = f"Dato recibido en ASCII: \n{data_bytes.decode('utf-8', errors='ignore')}\nDato recibido en bytes: \n{datos}"
                
                return datos, mensaje
            
            else:
                mensaje = "Sin datos que leer."
                return [], mensaje
            
        except AttributeError as e:
            mensaje = f"{e}\nNo hay puerto conectado."
            
            return [], mensaje
        
            
    def enviar_instruccion(self, tmuestreo, n):
        try:
            if self.periferico.is_open: 
                self.tiempo_muestreo = tmuestreo
                self.N_datos = n
                self.periferico.write(f"S{self.tiempo_muestreo}.{self.N_datos}\n".encode('utf-8'))
                mensaje = f"Enviado: S{self.tiempo_muestreo}.{self.N_datos}"
        except AttributeError:
            mensaje = "No hay puerto conectado."
            
        return mensaje