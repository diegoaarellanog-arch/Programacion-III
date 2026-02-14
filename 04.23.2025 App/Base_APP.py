# -*- coding: utf-8 -*-
"""
Created on Fri Apr 25 01:38:18 2025

@author: ASUS
"""
# =============================================================================
# CLASES
# =============================================================================
from PIL import Image, ImageTk
import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    
# Clase padre
class BaseVentana(tk.Tk):
    def __init__(self, titulo = "Ventana Base", size = "400x300"):
        super().__init__()
        self.title(titulo)
        self.geometry(size)
        self.configuracion_grid()
        
    def configuracion_grid(self, objeto = None, filas = 4, columnas = 2, minsz = 50, showcells = "no"):
        """Configura la distribución del grid y colores de fondo."""
        if objeto is None:
            objeto = self
            
            
        for i in range(filas):
            objeto.rowconfigure(i, weight = 1, minsize = minsz)  # Mantener el tamaño fijo
        for j in range(columnas):
            objeto.columnconfigure(j, weight = 1, minsize = minsz)
            
        if showcells == "yes":
            # Agregar color a las celdas
            for i in range(filas):
                for j in range(columnas):
                    color = "#f0f0f0" if (i + j) % 2 == 0 else "#d0d0d0"
                    label = tk.Label(objeto, text = "", bg = color)
                    label.grid(row = i, column = j, padx = 0, pady = 0, sticky = "nsew")
                
    def definir_marco(self, objeto = None, fila = 0, columna = 0, rowspan = 1, colspan = 1, color = '#f0f0f0'):
        """Crea marcos"""
        if objeto is None:
            objeto = self
            
        marco = tk.Frame(objeto, bg = color, bd = 2, relief = "groove")
        marco.grid(padx = 2, pady = 2, row = fila, column = columna, rowspan = rowspan, columnspan = colspan, sticky = "nsew")
        
        return marco

    def definir_boton(self, texto, comando, objeto = None, fila=0, columna=0, rowspan=1, colspan=1, estado = "normal", size = 8):
        """Crea un botón en el grid."""
        if objeto is None:
            objeto = self
        
        # Crear estilo personalizado
        style = ttk.Style()
        style.configure("Custom.TButton", font=("Arial", size))
        
        # Crear botón con ese estilo
        boton = ttk.Button(objeto, command = comando, state = estado, text = texto, style = "Custom.TButton")
        boton.grid(row = fila, column = columna, rowspan = rowspan, columnspan = colspan, padx = 0, pady = 0, sticky = "nsew")
        return boton

    def definir_input(self, objeto = None, ancho = 20, fila = 1, columna = 1, rowspan = 1, colspan = 1, estado = "normal"):
        """Crea un campo de entrada en el grid."""
        if objeto is None:
            objeto = self
            
        input_var = tk.StringVar()
        entrada = ttk.Entry(objeto, textvariable = input_var, width = ancho, state = estado)
        entrada.grid(row = fila, column = columna,  rowspan = rowspan, columnspan = colspan, sticky = "nsew")
        return entrada, input_var

    def definir_textarea(self, objeto = None, ancho = 40, alto = 1, fila = 2, columna = 0, rowspan = 1, colspan = 1):
        """Crea un área de texto en el grid."""
        if objeto is None:
            objeto = self
            
        textarea = tk.Text(objeto, width = ancho, height = alto, state = "disabled")
        textarea.grid(row = fila, column = columna,  rowspan = rowspan, columnspan = colspan, sticky = "nsew")
        return textarea

    def definir_selector(self, opciones, objeto = None, fila = 3, columna = 0, rowspan = 1, colspan = 1, estado = "readonly"):
        """Crea un selector desplegable."""
        if objeto is None:
            objeto = self
            
        opcion_var = tk.StringVar()
        opcion_var.set(opciones[0])
        menu = ttk.Combobox(objeto, textvariable = opcion_var, values = opciones, state = estado)
        menu.grid(row = fila, column = columna,  rowspan = rowspan, columnspan = colspan, sticky = "nsew")
        return menu, opcion_var

    def definir_canvas(self, figura, objeto = None, fila = 1, columna = 1, rowspan = 1, colspan = 1):
        if objeto is None:
            objeto = self
            
        canvas_frame = tk.Frame(objeto)
        canvas_frame.grid(row = fila, column = columna,  rowspan = rowspan, columnspan = colspan, sticky = "nsew")
        canvas = FigureCanvasTkAgg(figura, master = canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()
    
    def definir_label(self, texto, objeto = None, fila = 1, columna = 1, rowspan = 1, colspan = 1, alineacion = "nsew", estado = "normal"):
        if objeto is None:
            objeto = self
            
        label = tk.Label(objeto, text = texto, bg = objeto["bg"], state = estado)
        label.grid(row = fila, column = columna,  rowspan = rowspan, columnspan = colspan, sticky = alineacion)
        
        return label
    
    def cargar_imagen(self, ruta, fila1, columna1, objeto1, ancho=300, alto=300):
        try:
            imagen = Image.open(ruta)
            imagen = imagen.resize((ancho, alto))  # Redimensiona la imagen
            imagen_tk = ImageTk.PhotoImage(imagen)
    
            label = tk.Label(objeto1, image=imagen_tk)
            label.image = imagen_tk  # Guardar referencia para evitar que se borre
            label.grid(row=fila1, column=columna1, padx=10, pady=10)
            return imagen
        except Exception as e:
            texto = f"Error al cargar imagen: {e}"
            print(texto)
            return texto
            
    def cargar_imagen1(self, archivo, objeto1 = None, fila1 = 1, columna1 = 1):
        imagen = self.definir_imagen(archivo, objeto = objeto1, fila = fila1, columna = columna1) 
        
        return imagen

    def definir_imagen(self, archivo, objeto = None, fila = 1, columna = 1):
        if objeto is None:
            objeto = self
        
        imagen = tk.PhotoImage(file = archivo)
        label_imagen = tk.Label(objeto, image = imagen)
        label_imagen.image = imagen
        label_imagen.grid(row = fila, column = columna, sticky = "nsew")
        
        return label_imagen

    def actualizar_textarea(self, textarea, texto):
        """Agrega texto al área de texto."""
        textarea.insert(tk.END, texto + "\n")
        textarea.see(tk.END)