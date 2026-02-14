# -*- coding: utf-8 -*-
"""
Created on Tue Apr 22 23:06:57 2025

@author: ASUS
"""
# =============================================================================
# LIBRERIAS
# =============================================================================
from Graficas_Python import Graficar
from Comunicacion_USART_Python_Pic import ComunicacionUART
from Guardar_Datos import GuardarDatos
from Base_APP import BaseVentana
from Dataframes import Codificador


import os
import numpy as np
import pandas as pd
import tkinter as tk
import matplotlib.pyplot as plt
from keras import Sequential, Input
from keras.layers import Dense # MLP
from tensorflow.keras.utils import plot_model
from keras.callbacks import Callback
from tkinter import filedialog
#from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# =============================================================================
# CLASES
# =============================================================================



class EntrenamientoLogger(Callback):
    def __init__(self, text_widget, app):
        super().__init__()
        self.text_widget = text_widget
        self.app = app

    def on_epoch_end(self, epoch, logs=None):
        logs = logs or {}
        mensaje = f"Epoca {epoch + 1}/{self.params['epochs']} - Precision: {logs['accuracy']:.4f} - Perdidas: {logs['loss']:.4f}\n"
        self.text_widget.insert('end', mensaje)
        self.text_widget.see('end')  # Auto-scroll
        self.text_widget.update_idletasks()  # 🔄 ACTUALIZA EN TIEMPO REAL
        self.app.historial_loss.append(logs['loss'])
        self.app.historial_accuracy.append(logs['accuracy'])
        self.app.actualizar_grafica_entrenamiento()

# Clase APP
class APP(BaseVentana):
    def __init__(self):
        super().__init__("APP Captura de Datos", size = "1100x700")
        self.configure(bg = '#000000')
        self.UART = ComunicacionUART()
        self.codificador_df = Codificador()
        self.lectura = b'0'
        self.ncat = 0
        self.df_datos = {}
        self.historial_loss = []
        self.historial_accuracy = []
        self.ventana_ml = None
        
        # Preparar marcos
        self.marco1 = self.definir_marco(fila =  0, columna =  0, rowspan = 5, colspan = 10)
        self.marco2 = self.definir_marco(fila =  0, columna = 10, rowspan = 5, colspan =  5)
        self.marco3 = self.definir_marco(fila =  0, columna = 15, rowspan = 5, colspan =  5) #color = '#0c4070'
        self.marco4 = self.definir_marco(fila = 11, columna =  0, rowspan = 5, colspan = 20)
        self.marco5 = self.definir_marco(fila =  5, columna =  0, rowspan = 6, colspan = 20)
        
        
        # Configurar cuadriculas
        self.configuracion_grid(filas = 15, columnas = 20)
        self.configuracion_grid(objeto = self.marco1, filas = 25, columnas =  50, minsz = 10)
        self.configuracion_grid(objeto = self.marco2, filas = 25, columnas =  25, minsz = 10)
        self.configuracion_grid(objeto = self.marco3, filas =  1, columnas =   1 ,minsz = 10)
        self.configuracion_grid(objeto = self.marco4, filas = 20, columnas =   1, minsz = 10)
        self.configuracion_grid(objeto = self.marco5, filas = 30, columnas = 100, minsz = 10)
        
        # Marco 1
        selector2 = ["2400", "4800", "9600", "19200", "38400", "57600", "115200"]
        
        self.boton1 = self.definir_boton("Actualizar Puertos Disponibles"  , self.accion_boton1, fila =  3, columna =  1, rowspan = 3, colspan = 48, objeto = self.marco1)
        self.boton2 = self.definir_boton("Conectar "         , self.accion_boton2, fila =  7, columna =  1, rowspan = 3, colspan = 24, objeto = self.marco1)
        self.boton3 = self.definir_boton("Desconectar"       , self.accion_boton3, fila =  7, columna = 26, rowspan = 3, colspan = 23, objeto = self.marco1, estado = "disabled")
        self.boton4 = self.definir_boton("Enviar Instruccion", self.accion_boton4, fila = 15, columna =  1, rowspan = 3, colspan = 24, objeto = self.marco1, estado = "disabled")
        self.boton5 = self.definir_boton("Recibir Datos"     , self.accion_boton5, fila = 15, columna = 26, rowspan = 3, colspan = 23, objeto = self.marco1, estado = "disabled")
        self.entrada1, self.text_var1 = self.definir_input(fila = 19, columna = 13, rowspan = 3, colspan = 12, objeto = self.marco1, estado = "disabled")
        self.entrada2, self.text_var2 = self.definir_input(fila = 19, columna = 37, rowspan = 3, colspan = 12, objeto = self.marco1, estado = "disabled")
        self.label1 = self.definir_label("Tiempo de muestreo (ms): ", fila = 19, columna =  1, rowspan = 3, colspan = 12, alineacion = "e", objeto = self.marco1)
        self.label2 = self.definir_label("Numero de muestras: ", fila = 19, columna = 26, rowspan = 3, colspan = 11, alineacion = "e", objeto = self.marco1)
        self.label3 = self.definir_label("Captura de Datos:", fila = 0, columna = 1, rowspan = 3, colspan = 14, alineacion = "w", objeto = self.marco1)
        self.label6 = self.definir_label("Sin establecer comunicacion UART", fila = 0, columna = 15, rowspan = 3, colspan = 34, alineacion = "e", objeto = self.marco1)
        self.menu1, self.opcion_seleccionada1 = self.definir_selector([""], fila = 11, columna = 1, rowspan = 3, colspan = 24, objeto = self.marco1, estado = "readonly")
        self.menu2, self.opcion_seleccionada2 = self.definir_selector(selector2, fila = 11, columna = 26, rowspan = 3, colspan = 23, objeto = self.marco1, estado = "readonly")
        
        self.opcion_seleccionada2.set("")
        
        
        # Marco 2
        selector3 = ["Serie Temporal", "Histograma", "Cajas y Bigotes", "Transformada Rapidad de Furier"]
        selector4 = ["Componente de Aceleracion", "Velocidad Angular"]
        
        self.label4  = self.definir_label("Procesamiento de Datos:", fila = 0, columna = 1, rowspan = 3, colspan = 23, alineacion = "w", objeto = self.marco2)
        self.menu3, self.opcion_seleccionada3 = self.definir_selector(selector3, fila = 7, columna = 1, rowspan = 3, colspan = 11, objeto = self.marco2, estado = "disabled")
        self.menu4, self.opcion_seleccionada4 = self.definir_selector(selector4, fila = 7, columna = 13, rowspan = 3, colspan = 11, objeto = self.marco2, estado = "disabled")
        self.boton6  = self.definir_boton("Graficar", self.accion_boton6, fila = 3, columna = 1, rowspan = 3, colspan = 23, objeto = self.marco2, estado = "disabled")
        self.boton7  = self.definir_boton("Guardar"           , self.accion_boton7, fila = 11, columna =  1, rowspan =  3, colspan = 23, objeto = self.marco2, estado = "disabled")
        #self.boton8  = self.definir_boton("Exportar"          , self.accion_boton8, fila = 11, columna = 13, rowspan =  3, colspan = 11, objeto = self.marco2, estado = "disabled")
        self.boton9  = self.definir_boton("Finalizar Programa", self.accion_boton9, fila = 19, columna =  1, rowspan =  3, colspan = 23, objeto = self.marco2)
        self.boton10 = self.definir_boton("Gestor Red Neuronal MLP", self.accion_boton10, fila = 15, columna =  1, rowspan =  3, colspan = 23, objeto = self.marco2)
        
        self.opcion_seleccionada3.set("")
        self.opcion_seleccionada4.set("")
        
        # Marco 3
        self.after(50, self.cargar_imagen("universidad_ecci_logo.png", fila1 = 0, columna1 = 0, objeto1 = self.marco3))        
        
        
        # Marco 4
        self.textarea = self.definir_textarea(fila = 3, columna = 0, rowspan = 15, colspan = 1, objeto = self.marco4)
        self.label5 = self.definir_label("    Consola: ", fila = 1, columna = 0, rowspan = 1, colspan = 1, alineacion = "w", objeto = self.marco4)
        #self.marco4.lift()
        
        # Marco 5
        """
        
        
        self.canvas1 = self.definir_canvas(self.figura_obj.obtener_figura(), fila = 0, columna =  0, rowspan = 30, colspan = 33, objeto = self.marco5)
        self.canvas2 = s+elf.definir_canvas(self.figura_obj.obtener_figura(), fila = 0, columna = 33, rowspan = 30, colspan = 33, objeto = self.marco5)
        self.canvas3 = self.definir_canvas(self.figura_obj.obtener_figura(), fila = 0, columna = 66, rowspan = 30, colspan = 33, objeto = self.marco5)
        """
        self.accion_boton1()
        
        
        
    def accion_boton1(self):
        """Acción cuando se presiona el botón 'Enlistar Puertos'."""
        puertos, texto = self.UART.enlistar_puertos()
        if puertos == []:
            puertos = [""]
            
        nuevas_opciones = puertos
        self.menu1["values"] = nuevas_opciones
        self.opcion_seleccionada1.set("")
        self.opcion_seleccionada2.set("")
                
        self.textarea.config(state = "normal")
        self.actualizar_textarea(self.textarea, texto)  
        self.textarea.config(state = "disabled")
        
    def accion_boton2(self):
        """Acción cuando se presiona el botón 'Conectar'."""
        puerto = self.opcion_seleccionada1.get()
        bauds = self.opcion_seleccionada2.get()
        
        if puerto == "" or bauds == "": 
            texto = "No hay seleccion de puerto y/o baudios"
        else:
            texto = self.UART.conectar_periferico(puerto, int(bauds))     
            
        if texto[:9] == "El Puerto":
            self.boton3.config(state = "normal")
            self.boton4.config(state = "normal")
            self.entrada1.config(state = "normal")
            self.entrada2.config(state = "normal")
            self.menu1.config(state = "disabled")
            self.menu2.config(state = "disabled")
            self.boton6.config(state = "normal")
            self.menu3.config(state = "readonly")
            self.menu4.config(state = "readonly")
            self.label6.config(text = f"comunicado con {self.UART.nombre}")
            
        self.textarea.config(state = "normal")
        self.actualizar_textarea(self.textarea, texto)  
        self.textarea.config(state = "disabled")

    def accion_boton3(self):
        """Acción cuando se presiona el botón 'Desconectar'."""
        texto = self.UART.desconectar_periferico()
        
        if texto[:9] == "El Puerto":
            self.boton3.config(state = "disabled")
            self.boton4.config(state = "disabled")
            self.entrada1.config(state = "disabled")
            self.entrada2.config(state = "disabled")
            self.boton6.config(state = "disabled")
            self.menu1.config(state = "readonly")
            self.menu2.config(state = "readonly")
            #self.boton8.config(state = "disabled")
            self.menu3.config(state = "disabled")
            self.menu4.config(state = "disabled")
        
        self.textarea.config(state = "normal")
        self.actualizar_textarea(self.textarea, texto)  
        self.textarea.config(state = "disabled")
       
    def accion_boton4(self):
        """Acción cuando se presiona el botón 'Enviar Instruccion'."""
        tmuestreo = self.text_var1.get()
        n = self.text_var2.get()
        
        self.UART.periferico.reset_input_buffer()
        texto = self.UART.enviar_instruccion(tmuestreo, n)
        
        self.boton5.config(state = "normal")
        
        self.textarea.config(state = "normal")
        self.actualizar_textarea(self.textarea, texto)  
        self.textarea.config(state = "disabled")
        
    def accion_boton5(self):
        """Acción cuando se presiona el botón 'Recibir Datos'."""
        try:
            self.lectura.clear()
        except:
            pass
        
        self.lectura, texto = self.UART.recibir_datos()
        
        if texto[:4] == "Dato":
            self.boton7.config(state = "normal")
            #self.boton8.config(state = "normal")
            self.menu3.config(state = "readonly")
            texto = "Datos recibidos"
            
        self.boton7.config(state = "normal")
        self.boton5.config(state = "disabled")
        
        self.textarea.config(state = "normal")
        self.actualizar_textarea(self.textarea, texto)  
        self.textarea.config(state = "disabled")        
        
    def accion_boton6(self):
        """Acción cuando se presiona el botón 'Graficar'."""
        
        ylabels = ["Ax", "Ay", "Az", "Gx", "Gy", "Gz"]
        xlabels = "No. Muestra"
        titulos = ["Componente de Aceleracion", "Velocidad Angular"]
        subtitulos = [" X", " Y", " Z", " X", " Y", " Z"]
        texto = None
        
        try: 
            grafica = self.opcion_seleccionada3.get()
            series_datos = self.datos_guardados.exportar_datos()
            
            if self.opcion_seleccionada4.get() == "Componente de Aceleracion":
                opciona = 0
                opcionb = opciona
            elif self.opcion_seleccionada4.get() == "Velocidad Angular":
                opciona = 1
                opcionb = opciona
                opciona = 3
            else:
                texto = "Seleccione el tipo de variable"
                
            if grafica == "Serie Temporal":
                self.canvas1 = self.definir_canvas(Graficar.graficar_serie_temporal(series_datos[:, opciona + 0], titulo = titulos[opcionb] + subtitulos[opciona + 0], labelx = xlabels, labely = ylabels[opciona + 0]), fila = 0, columna =  0, rowspan = 30, colspan = 33, objeto = self.marco5)
                self.canvas2 = self.definir_canvas(Graficar.graficar_serie_temporal(series_datos[:, opciona + 1], titulo = titulos[opcionb] + subtitulos[opciona + 1], labelx = xlabels, labely = ylabels[opciona + 1]), fila = 0, columna = 33, rowspan = 30, colspan = 33, objeto = self.marco5)
                self.canvas3 = self.definir_canvas(Graficar.graficar_serie_temporal(series_datos[:, opciona + 2], titulo = titulos[opcionb] + subtitulos[opciona + 2], labelx = xlabels, labely = ylabels[opciona + 2]), fila = 0, columna = 66, rowspan = 30, colspan = 33, objeto = self.marco5)
            elif grafica == "Histograma":
                self.canvas1 = self.definir_canvas(Graficar.graficar_histograma(series_datos[:, opciona + 0], titulo = titulos[opcionb] + subtitulos[opciona + 0], labelx = xlabels, labely = ylabels[opciona + 0]), fila = 0, columna =  0, rowspan = 30, colspan = 33, objeto = self.marco5)
                self.canvas2 = self.definir_canvas(Graficar.graficar_histograma(series_datos[:, opciona + 1], titulo = titulos[opcionb] + subtitulos[opciona + 1], labelx = xlabels, labely = ylabels[opciona + 1]), fila = 0, columna = 33, rowspan = 30, colspan = 33, objeto = self.marco5)
                self.canvas3 = self.definir_canvas(Graficar.graficar_histograma(series_datos[:, opciona + 2], titulo = titulos[opcionb] + subtitulos[opciona + 2], labelx = xlabels, labely = ylabels[opciona + 2]), fila = 0, columna = 66, rowspan = 30, colspan = 33, objeto = self.marco5)
            elif grafica == "Cajas y Bigotes":
                self.canvas1 = self.definir_canvas(Graficar.graficar_cajas_y_bigotes(series_datos[:, opciona + 0], titulo = titulos[opcionb] + subtitulos[opciona + 0], labelx = xlabels, labely = ylabels[opciona + 0]), fila = 0, columna =  0, rowspan = 30, colspan = 33, objeto = self.marco5)
                self.canvas2 = self.definir_canvas(Graficar.graficar_cajas_y_bigotes(series_datos[:, opciona + 1], titulo = titulos[opcionb] + subtitulos[opciona + 1], labelx = xlabels, labely = ylabels[opciona + 1]), fila = 0, columna = 33, rowspan = 30, colspan = 33, objeto = self.marco5)
                self.canvas3 = self.definir_canvas(Graficar.graficar_cajas_y_bigotes(series_datos[:, opciona + 2], titulo = titulos[opcionb] + subtitulos[opciona + 2], labelx = xlabels, labely = ylabels[opciona + 2]), fila = 0, columna = 66, rowspan = 30, colspan = 33, objeto = self.marco5)
            elif grafica == "Transformada Rapidad de Furier":
                self.canvas1 = self.definir_canvas(Graficar.graficar_FFT(series_datos[:, opciona + 0], titulo = titulos[opcionb] + subtitulos[opciona + 0], labelx = xlabels, labely = ylabels[opciona + 0]), fila = 0, columna =  0, rowspan = 30, colspan = 33, objeto = self.marco5)
                self.canvas2 = self.definir_canvas(Graficar.graficar_FFT(series_datos[:, opciona + 1], titulo = titulos[opcionb] + subtitulos[opciona + 1], labelx = xlabels, labely = ylabels[opciona + 1]), fila = 0, columna = 33, rowspan = 30, colspan = 33, objeto = self.marco5)
                self.canvas3 = self.definir_canvas(Graficar.graficar_FFT(series_datos[:, opciona + 2], titulo = titulos[opcionb] + subtitulos[opciona + 2], labelx = xlabels, labely = ylabels[opciona + 2]), fila = 0, columna = 66, rowspan = 30, colspan = 33, objeto = self.marco5)
            else:
                if texto is None:
                    texto = "Seleccione el tipo de grafica"
                else:
                    texto = texto + " y tipo de grafica"
        except AttributeError:
            texto = "No hay datos  guardados"
        
        
                
        if texto is not None:
            self.textarea.config(state = "normal")
            self.actualizar_textarea(self.textarea, texto)  
            self.textarea.config(state = "disabled")


    def accion_boton7(self):
        """Acción cuando se presiona el botón 'Guardar'."""
        
        self.datos_guardados = GuardarDatos(6)
        texto, datos_np = self.datos_guardados.guardar_datos(self.lectura)
        
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            title="Guardar como"
        )
        if filepath:
            np.savetxt(filepath, datos_np, delimiter=",", fmt="%.4f")
            texto = texto + ". Guardado en " + filepath
            self.lectura.clear()
        else:
            texto = texto + ". Guardado cancelado por el usuario"
        
        
        self.textarea.config(state = "normal")
        self.actualizar_textarea(self.textarea, texto)  
        self.textarea.config(state = "disabled")        

    def accion_boton8(self):
        texto = f"Datos guardados: {self.datos_guardados.exportar_datos()}"
        
        self.textarea.config(state = "normal")
        self.actualizar_textarea(self.textarea, texto)  
        self.textarea.config(state = "disabled")   
        
    def accion_boton9(self):
        """Acción cuando se presiona el botón 'Enviar Instruccion'."""
        self.accion_boton3()
        self.destroy()
        self.cerrar_ventana_ml()

    def accion_boton10(self):
        """Accion cuando se presiona el boton de 'Abrir Ventana Modelo Machine Learning'."""
        if self.ventana_ml is None or not tk.Toplevel.winfo_exists(self.ventana_ml):
            self.ventana_ml = tk.Toplevel(self)
            self.ventana_ml.title("Gestor Red Neuronal MLP")
            self.ventana_ml.geometry("800x400")
            self.ventana_ml.configure(bg = '#000000')
            
            self.marco7 = self.definir_marco(fila =  0, columna =  0, rowspan = 9, colspan = 20, objeto = self.ventana_ml)
            
            self.configuracion_grid(objeto = self.ventana_ml, filas = 15, columnas = 20)
            self.configuracion_grid(objeto = self.marco7, filas = 50, columnas =  50, minsz = 10) 
            
            
            self.label7 = self.definir_label("No. de Capas:", fila = 1, columna = 1, rowspan = 2, colspan = 9, alineacion = "w", objeto = self.marco7)
            self.entrada3, self.text_var3 = self.definir_input(fila = 1, columna = 10, rowspan = 2, colspan = 2, objeto = self.marco7)
            self.text_var3.trace_add("write", self.actualizar_selector3)
            
            self.label8 = self.definir_label("Selector de Capa:", fila = 4, columna = 1, rowspan = 2, colspan = 9, alineacion = "w", objeto = self.marco7)
            self.menu4, self.opcion_seleccionada4 = self.definir_selector([""], fila = 4, columna = 10, rowspan = 2, colspan = 2, objeto = self.marco7, estado = "disabled")
            self.opcion_seleccionada4.trace_add("write", self.opcion_cambiada4)
            
            self.label0 = self.definir_label("No. Neuronas de Capa Seleccionada:", fila = 7, columna = 1, rowspan = 2, colspan = 9, alineacion = "w", objeto = self.marco7)
            self.entrada4, self.text_var4 = self.definir_input(fila = 7, columna = 10, rowspan = 2, colspan = 2, objeto = self.marco7, estado = "disabled")
            self.text_var4.trace_add("write", self.entrada_actualizada4)
            
            self.boton12 = self.definir_boton("Crear Red Neuronal MLP", self.accion_boton12, fila = 17, columna = 1, rowspan = 3, colspan = 11, objeto = self.marco7, estado = "disabled")
            
            self.label11 = self.definir_label("No. Epocas de Entrenamiento:", fila = 10, columna = 1, rowspan = 2, colspan = 9, alineacion = "w", objeto = self.marco7)
            self.entrada5, self.text_var5 = self.definir_input(fila = 10, columna = 10, rowspan = 2, colspan = 2, objeto = self.marco7, estado = "disabled")
            self.text_var5.trace_add("write", self.entrada_actualizada5)
            
            self.boton11 = self.definir_boton("Cargar sets de datos", self.accion_boton11, fila = 13, columna = 1, rowspan = 3, colspan = 11, objeto = self.marco7, estado = "normal")
            
            #self.boton13 = self.definir_boton("Empezar Entrenamiento", self.accion_boton13, fila = 21, columna = 1, rowspan = 3, colspan = 11, objeto = self.marco7, estado = "disabled")
            self.boton14 = self.definir_boton("Visualizar Red Neuronal", self.accion_boton11, fila = 25, columna = 1, rowspan = 3, colspan = 7, objeto = self.marco7, estado = "disabled")
            self.boton15 = self.definir_boton("Exportar Red Neuronal", self.accion_boton11, fila = 25, columna = 9, rowspan = 3, colspan = 3, objeto = self.marco7, estado = "disabled")
            
            self.label9 = self.definir_label("Consola: ", fila = 29, columna = 1, rowspan = 1, colspan = 48, alineacion = "w", objeto = self.marco7)
            self.textarea1 = self.definir_textarea(fila = 31, columna = 1, rowspan = 8, colspan = 35, objeto = self.marco7)
            
            # Cuando se cierre la ventana, poner a None la referencia
            self.ventana_ml.protocol("WM_DELETE_WINDOW", self.cerrar_ventana_ml)
            texto = "Ventana 'Modelo de Machine Learning' ha sido abierta"
        else:
            texto = "Ventana 'Modelo de Machine Learning' ya esta abierta"
            
        self.textarea.config(state = "normal")
        self.actualizar_textarea1(self.textarea, texto)  
        self.textarea.config(state = "disabled")   
        
    def entrada_actualizada4(self, *args):
        if self.text_var4.get().isdigit():
            self.neuronas[int(self.opcion_seleccionada4.get()) - 1] = int(self.text_var4.get())
            self.boton10.config(state = "normal")        
        else:
            self.textarea1.config(state = "normal")
            self.actualizar_textarea(self.textarea1, "'No. Neuronas de Capa Seleccionada' debe ser un valor numerico")  
            self.textarea1.config(state = "disabled")
            self.boton10.config(state = "disabled") 
                    
    def entrada_actualizada5(self, *args):
        self.boton12.config(state = "normal")
        if self.text_var5.get().isdigit():
            self.epocas = int(self.text_var5.get())
        else:
            self.textarea1.config(state = "normal")
            self.actualizar_textarea(self.textarea1, "'No. Epocas de Entrenamiento' debe ser un valor numerico")  
            self.textarea1.config(state = "disabled")
            
    
    def opcion_cambiada4(self, *args):
        if self.opcion_seleccionada4.get().isdigit():
            self.entrada4.config(state = "normal")
            self.text_var4.set(self.neuronas[int(self.opcion_seleccionada4.get()) - 1])
        else:
            self.entrada4.config(state = "disabled")
        
    def actualizar_selector3(self, *args):
        self.capas = self.text_var3.get()
        self.menu4.config(state = "readonly")
        
        if self.capas.isdigit():    
            self.capas = int(self.capas)
            nuevas_opciones = [str(i) for i in range(1, self.capas)]
            self.neuronas = [1 for i in range(0, self.capas)]
            self.menu4["values"] = nuevas_opciones
        	
            # Opcional: resetear selección si es necesario
            if self.opcion_seleccionada4.get() not in nuevas_opciones:
                self.opcion_seleccionada4.set("")
        else:
            self.textarea1.config(state = "normal")
            self.actualizar_textarea(self.textarea1, "'No. de Capas' debe ser un valor numerico")  
            self.textarea1.config(state = "disabled")
            
            self.menu4["values"] = [""]
            self.opcion_seleccionada4.set("")
            self.menu4.config(state = "disabled")
        
    def cerrar_ventana_ml(self):
        """Cerrar la ventana ML y limpiar referencia."""
        if self.ventana_ml is not None:
            self.ventana_ml.destroy()
            self.ventana_ml = None
            
    def accion_boton11(self):
        """Permite al usuario seleccionar un archivo Excel y lo carga en un DataFrame."""
        self.df_datos.clear()
        
        archivos = filedialog.askopenfilenames(
            title="Seleccionar archivo Excel",
            filetypes=[("Archivos Excel", "*.csv")]
        )
        
        if archivos:
            texto = ""
            columnas = ["Ax", "Ay", "Az", "Gx", "Gy", "Gz"]
            
            try:
                for idx, archivo in enumerate(archivos):
                    nombre_archivo = os.path.basename(archivo)
                    if archivo.endswith(".csv"):
                        self.df_datos[idx] = pd.read_csv(archivo, delimiter=",", header = None, names = columnas)
                        self.df_datos[idx]['Out'] = idx
                        texto = texto + f"Archivo {nombre_archivo} cargado correctamente con {self.df_datos[idx].shape[0]} filas y {self.df_datos[idx].shape[1]} columnas.\n"
                        
                        self.ncat = self.ncat + 1 
                self.df_modelo = pd.concat(self.df_datos.values(), ignore_index = True)
                                        
                self.X, self.Y = self.codificador_df.distribuir("Out", df = self.df_modelo)
                self.X_train, self.X_test, self.Y_train, self.Y_test = self.codificador_df.distribuir_entrenamiento(X = self.X, Y = self.Y)
                self.X_train, self.X_test = self.codificador_df.escalado(X_test = self.X_test, X_train = self.X_train)
                texto = texto + "Se compilaron los sets de datos cargados en el siguiente dataframe: \n" + self.df_modelo.head(3).to_string(index = False) + "\n... ... ... ... ... ... ...\n" + self.df_modelo.tail(3).to_string(index = False, header = False) 
            except Exception as e:
                texto = f"Error al cargar el archivo: {str(e)}"
        else:
            texto = "Carga cancelada por el usuario."
        
        
        
        """
        if archivo:
            try:
               # if
                self.df_datos = pd.read_excel(archivo)
                texto = f"Archivo cargado correctamente con {self.df_datos.shape[0]} filas y {self.df_datos.shape[1]} columnas."
                print(self.df_datos)
            except Exception as e:
                texto = f"Error al cargar el archivo: {str(e)}"
        else:
            texto = "Carga cancelada por el usuario."
        """
        print(self.df_modelo)
        self.entrada5.config(state = "normal")
        
        # Mostrar mensaje en la consola
        self.textarea1.config(state="normal")
        self.actualizar_textarea(self.textarea1, texto)
        self.textarea1.config(state="disabled")
    
    def accion_boton12(self):
        
        modelo = Sequential()
        
        modelo.add(Input(shape = (self.X.shape[1],))) #cada de entrada
        for capa in range(0, self.capas - 1):
            modelo.add(Dense(self.neuronas[capa], activation = "relu")) #capas oculta
        self.neuronas[-1] = self.ncat
        modelo.add(Dense(self.neuronas[-1], activation = "softmax")) #capa de salida
        
        self.textarea1.config(state="normal")
        modelo.compile(optimizer = 'adam', loss = 'sparse_categorical_crossentropy', metrics = ['accuracy'])
        #historia = modelo.fit(self.X_train, self.Y_train, epochs = self.epocas, verbose = 1)
        historia = modelo.fit(self.X_train, self.Y_train, epochs = self.epocas, verbose = 0, callbacks = [EntrenamientoLogger(self.textarea1, self)])
        self.textarea1.config(state="disabled")
        
        self.weights(modelo.layers, 3)
        self.scaling(self.codificador_df.sc,3)
        self.layers(modelo.layers)
        #plot_model(modelo, show_shapes=True, show_layer_names=True, to_file="modelo.png")
        #self.after(50, lambda: self.cargar_imagen("modelo.png", fila1=1, columna1=12, objeto1=self.marco7, alto = 800))
  
    def actualizar_grafica_entrenamiento(self):
        if hasattr(self, "canvas_grafica_entrenamiento"):
            self.canvas_grafica_entrenamiento.get_tk_widget().destroy()
    
        fig, ax = plt.subplots(figsize=(5, 3))
        ax.plot(self.historial_loss, label="Perdidas", color="red", marker="o")
        ax.plot(self.historial_accuracy, label="Precision", color="blue", marker="x")
        ax.set_title("Entrenamiento")
        ax.set_xlabel("Época")
        ax.set_ylabel("Valor")
        ax.legend()
        ax.grid(True)

        self.canvas_grafica_entrenamiento = FigureCanvasTkAgg(fig, master = self.marco7)
        self.canvas_grafica_entrenamiento.draw()
        self.canvas_grafica_entrenamiento.get_tk_widget().grid(row = 1, column = 13, rowspan = 28, columnspan = 15)

    
    def weights(self, layer,n):
        dim=len(layer);
        W="\n\n///////////////////////////////// Variables Red Neuronal /////////////////////////////////\n"
        b="\n"
        for k in range(dim):
    
            weights = layer[k].get_weights()[0].T
            biases  = layer[k].get_weights()[1]
    
            rowB = biases.shape[0]
    
    
            rowW = weights.shape[0]
            colW = weights.shape[1]
            W = W+"double a"+str(k)+"["+str(colW)+"];\n"
            W = W+"double W"+str(k+1)+"[" + str(rowW) + "][" +str(colW) + "] = {{"
            for i in range(rowW):
                for j in range(colW):
                    if j==colW-1:
                        W = W+str(round(weights[i][j],n))+"}"
                    else:
                        W = W+str(round(weights[i][j],n))+","
                if i==rowW-1:
                    W = W +"};\n"
                else:
                    W = W +",{"
    
            b = b+ "double b"+str(k+1)+"[" + str(rowB) + "]= {"
            for i in range(rowB):
                if i==rowB-1:
                    b = b+str(round(biases[i],n))+"};\n"
                else:
                    b = b+str(round(biases[i],n))+","
        W = W+"double a"+str(dim)+"["+str(rowB)+"];"
        b = b + "double aux = 0.0;\n"
        b = b + "//////////////////////////////////////////////////////////////////\n\n\n"
    
        print(W,b)
    
    def scaling(self, scaler,n):
        meanData = "///////////////////////////////// Preprocesamiento Red Neuronal /////////////////////////////////\n"
        dim = scaler.mean_.shape[0]
        meanData =meanData+ "double mean["+str(dim)+"]={"
        stdData = "double dstd["+str(dim)+"]={"
    
        for i in range(dim):
            if i==dim-1:
                meanData = meanData+str(round(scaler.mean_[i],n))+"};"
                stdData = stdData+str(round(np.sqrt(scaler.var_[i]),n))+"};"
            else:
                meanData = meanData+str(round(scaler.mean_[i],n))+","
                stdData = stdData+str(round(np.sqrt(scaler.var_[i]),n))+","
    
        print(meanData)
        print(stdData)
        print("///////////////////////////////////////////////////////////////////////////////////////////////////////\n\n")
    
    def layers(self, layer):
        print("///////////////////////////////// Estructura Red Neuronal /////////////////////////////////")
        for k in range(len(layer)):
    
            weights = layer[k].get_weights()[0].T;
            biases  = layer[k].get_weights()[1];
    
            rowB = biases.shape[0]
            rowW = weights.shape[0]
            colW = weights.shape[1]
    
            if layer[k].get_config()['activation']=='softmax':
                capa = "double aux1 = 0;\nfor(int i = 0 ; i<"+str(rowW)+"; i++ ) {aux=0.0;for(int j = 0 ; j <"+str(colW)+" ; j++ )"
                capa = capa+"{ aux=aux+W"+str(k+1)+"[i][j]*a"+str(k)+"[j];} a"+str(k+1)+"[i]=(aux+b"+str(k+1)+"[i]);aux1=aux1+exp(a"+str(k+1)+"[i]);}"
                capa = capa+"\ndouble minimo = 0.0;"
                capa = capa+"\nint classes = 0;"
                capa = capa+ "\nfor(int i = 0;  i<"+str(rowW)+"; i++){a"+str(k+1)+"[i] = exp(a"+str(k+1)+"[i])/aux1;"+"if(a"+str(k+1)+"[i]>minimo){minimo=a"+str(k+1)+"[i];classes=i;}}"
            else:
               capa = "for(int i = 0 ; i<"+str(rowW)+"; i++ ) {aux=0.0;for(int j = 0 ; j <"+str(colW)+" ; j++ ) { aux=aux+W"+str(k+1)+"[i][j]*a"+str(k)+"[j];} a"+str(k+1)+"[i]="+layer[k].get_config()['activation']+"(aux+b"+str(k+1)+"[i]);}"
    
            print(capa)
        print("//////////////////////////////////////////////////////////////////////////////////////////\n\n")
# Ejecutar la aplicación
        

if __name__ == "__main__":
    app = APP()
    app.mainloop()
    
    