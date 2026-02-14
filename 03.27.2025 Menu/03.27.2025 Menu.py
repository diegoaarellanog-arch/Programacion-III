# -*- coding: utf-8 -*-
"""
Created on Thu Mar 27 19:00:57 2025

@author: ASUS
"""

# =============================================================================
# LIBRERIAS
# =============================================================================

import numpy as np
from Graficas_Python import Graficar
from Comunicacion_USART_Python_Pic import ComunicacionUART
from Guardar_Datos import GuardarDatos

# =============================================================================
# MAIN
# =============================================================================

# Inicializacion de variables
bandera_menu = 0
bucle = True
opcion_menu = ""
lectura = []

# Inicializacion de objetos
UART = ComunicacionUART()


# Inicializacion listas para la creacion del menu
metodos_serial = [nombre for nombre, valor in ComunicacionUART.__dict__.items() if callable(valor) and not nombre.startswith('_')]
metodos_graficas = [nombre for nombre, valor in Graficar.__dict__.items() if callable(valor) and not nombre.startswith('_')]
metodos_datos = [nombre for nombre, valor in GuardarDatos.__dict__.items() if callable(valor) and not nombre.startswith('_')]
metodos = metodos_serial + metodos_datos + metodos_graficas
metodos = [s.replace("_", " ").capitalize() for s in metodos]
metodos.append("Finalizar programa")

# Ciclo infinito
while(bucle):
    # Imprime el menu
    print("\n******** MENU ********\n\nAcciones disponibles:")
    for idx, metodo in enumerate(metodos, 1):
        print(f"{idx}.\t{metodo}")
        
    opcion_menu = input("\nIngrese el valor numerico de la accion que desea realizar >> ")

    if opcion_menu == "1": # Conectar periferico
        try:
            puerto = int(input("Ingrese el numero de puerto a usar >> "))
            bauds = int(input("Ingrese la velocidad de comunicacion en baudios a usar (9600 es un valor standard para PICs) >> "))
            UART.conectar_periferico(puerto, bauds)
        except ValueError as e:
            input(f"{e}\nError ingresando los datos, porfavor vuelva a intentarlo. Presione enter para continuar")
    elif opcion_menu == "2": # Desconectar periferico
        UART.desconectar_periferico()
    elif opcion_menu == "3": # Enlistar puertos
        UART.enlistar_puertos()
    elif opcion_menu == "4": # Recibir datos
        lectura = UART.recibir_datos()
    elif opcion_menu == "5": # Enviar datos
        UART.enviar_instruccion() 
    elif opcion_menu == "6": # Guardar datos
        datos = np.array(lectura)
        faltantes = len(datos) % 3
        datos = np.append(datos, [0] * (faltantes - 1)) # Rellena de 0 para poder redimensionar el array a [n][3]
        datos = datos.reshape(-1, 3)  # Convertir a (n/3, 3)
        
        print(datos)
        n_registros = round(len(lectura) / 3)
        datos_guardados = GuardarDatos(n_registros, 3)
        
        index = []
        for idx in range(n_registros):
            index.append(idx)
            texto = ",".join(x.decode('utf-8') for x in datos[idx, :])  # Convertir solo la fila idx a texto
            datos_guardados.guardar_datos(texto, idx)
        lectura.clear()
    elif opcion_menu == "7": # Exportar datos
        print(datos_guardados.exportar_datos)
    elif opcion_menu == "8": # Graficar serie temporal
        series_datos = datos_guardados.exportar_datos()
        for i in range (3):
            Graficar.graficar_serie_temporal(series_datos[:, i])
    elif opcion_menu == "9": # Graficar histograma
        series_datos = datos_guardados.exportar_datos()
        for i in range (3):
            Graficar.graficar_histograma(series_datos[:, i])
    elif opcion_menu == "10": # Graficar cajas y bigotes
        series_datos = datos_guardados.exportar_datos()
        Graficar.graficar_cajas_y_bigotes(series_datos)
    elif opcion_menu == "11": # Graficar FFT
        series_datos = datos_guardados.exportar_datos()
        for i in range (3):
            Graficar.graficar_FFT(series_datos[:, i])
    elif opcion_menu == "12": 
        try:
            if UART.periferico.is_open:
                UART.desconectar_periferico()
        finally:    
            bucle = False
            print("Programa terminado...")