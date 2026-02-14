import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Clase padre
class BaseVentana(tk.Tk):
    def __init__(self, titulo="Ventana Base", size="400x300"):
        super().__init__()
        self.title(titulo)
        self.geometry(size)
        self.configuracion_grid()
    
    def configuracion_grid(self, filas=4, columnas=2):
        """Configura la distribución del grid y colores de fondo."""
        for i in range(filas):
            self.rowconfigure(i, weight=1, minsize=50)  # Mantener el tamaño fijo
        for j in range(columnas):
            self.columnconfigure(j, weight=1, minsize=50)

        # Agregar color a las celdas
        for i in range(filas):
            for j in range(columnas):
                color = "#f0f0f0" if (i + j) % 2 == 0 else "#d0d0d0"
                label = tk.Label(self, text=f"Fila {i}, Columna {j}", bg=color, width=20, height=5)
                label.grid(row=i, column=j, padx=5, pady=5, sticky="nsew")

    def definir_boton(self, texto, comando, fila=0, columna=0, rowspan=1, colspan=1):
        """Crea un botón en el grid."""
        boton = ttk.Button(self, text=texto, command=comando)
        boton.grid(row=fila, column=columna, rowspan=rowspan, columnspan=colspan, padx=10, pady=10, sticky="nsew")
        return boton

    def definir_input(self, ancho=20, fila=1, columna=1, rowspan=1, colspan=1):
        """Crea un campo de entrada en el grid."""
        input_var = tk.StringVar()
        entrada = ttk.Entry(self, textvariable=input_var, width=ancho)
        entrada.grid(row=fila, column=columna, padx=10, pady=10, rowspan=rowspan, columnspan=colspan, sticky="nsew")
        return entrada, input_var

    def definir_textarea(self, ancho=40, alto=10, fila=2, columna=0, rowspan=1, colspan=1):
        """Crea un área de texto en el grid."""
        textarea = tk.Text(self, width=ancho, height=alto)
        textarea.grid(row=fila, column=columna, padx=10, pady=10, rowspan=rowspan, columnspan=colspan, sticky="nsew")
        return textarea

    def actualizar_textarea(self, textarea, texto):
        """Agrega texto al área de texto."""
        textarea.insert(tk.END, texto + "\n")
        textarea.see(tk.END)

    def definir_selector(self, opciones, fila=3, columna=0, rowspan=1, colspan=1):
        """Crea un selector desplegable."""
        opcion_var = tk.StringVar()
        opcion_var.set(opciones[0])
        menu = ttk.Combobox(self, textvariable=opcion_var, values=opciones, state="readonly")
        menu.grid(row=fila, column=columna, padx=10, pady=10, rowspan=rowspan, columnspan=colspan, sticky="nsew")
        return menu, opcion_var

    def definir_canvas(self, figura, fila=1, columna=1, rowspan=1, colspan=1):
        canvas_frame=tk.Frame(self)
        canvas_frame.grid(row=fila, column=columna, padx=10, pady=10, rowspan=rowspan, columnspan=colspan, sticky="nsew")
        canvas=FigureCanvasTkAgg(figura, master=canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()
    def definir_label(self, texto,fila=1, columna=1, rowspan=1, colspan=1 ):
        label = tk.Label(text=texto)
        label.grid(row=fila, column=columna, padx=10, pady=10, rowspan=rowspan, columnspan=colspan, sticky="nsew")

class Figura:
    def __init__(self):
        self.fig, self.ax=plt.subplots()
        self.ax.plot([0, 1, 2, 3], [0,5,7,9], label="Sensor T")
        self.ax.set_title("Gráfico de sensor")
        self.ax.legend()
    def obtener_figura(self):
        return self.fig
        

# Clase APP
class APP(BaseVentana):
    def __init__(self):
        super().__init__("APP Captura de Datos", size="900x500")
        
        # Configurar la cuadrícula
        self.configuracion_grid(filas=4, columnas=10)

        # Definir elementos en la interfaz
        self.boton = self.definir_boton("Cargar", self.accion_boton, fila=0, columna=0, rowspan=1, colspan=2)
        self.entrada, self.text_var = self.definir_input(fila=0, columna=2, rowspan=1, colspan=2)
        self.textarea = self.definir_textarea(fila=0, columna=4, rowspan=1, colspan=2)
        self.menu, self.opcion_seleccionada = self.definir_selector(["Opción 1", "Opción 2", "Opción 3"], fila=0, columna=6, rowspan=1, colspan=2)
        
        self.figura_obj=Figura()
        self.canvas=self.definir_canvas(self.figura_obj.obtener_figura(), fila=0, columna=8, rowspan=2, colspan=2)
        self.label=self.definir_label("Conectar",fila=1, columna=0, rowspan=1, colspan=2 )

    def accion_boton(self):
        """Acción cuando se presiona el botón 'Cargar'."""
        texto = self.text_var.get()
        self.actualizar_textarea(self.textarea, f"Ingresando {texto}")

   


# Ejecutar la aplicación
app = APP()
app.mainloop()
