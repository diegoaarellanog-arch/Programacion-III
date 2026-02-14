# -*- coding: utf-8 -*-
"""
Created on Sat Mar  1 08:27:45 2025

@author: ASUS
"""


class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.cantidad = 0
                
    def Menu(self):
        Opciones = [
            "Agregar un libro",
            "Consultar existencia y cantidad de un libro",
            "Realizar un prestamo",
            "Eliminar un libro",
            "Finalizar programa"
        ]
        bucle = True
        
        while(bucle):
            print("\n**************************************\n\t\tBIBLIOTECA\n")
            for i, item in enumerate(Opciones, start = 1):
                print(f"{i}. {item}")

            print(f"Libros disponibles actualmente: {self.cantidad}")
            
            try:
                opcion = int(input("\nDigite el numero de la opcion que desea hacer >> "))
            except ValueError:
                input("\nEntrada invalida, porfavor solo ingrese valores numericos. \nPresione enter para continuar")
            else:
                bucle = False
                    
        return opcion
        
    def AgregarLibro(self):
        titulo = input("Ingrese el título del libro >> ")
        autor = input("Ingrese el autor del libro >> ")
        año = int(input("Ingrese el año de publicaion >> "))
        editorial = input("Ingrese la editorial >> ")
        ISBN = input("Ingrese el ISBN >> ")
        cantidad = int(input("Ingrese la cantidad de copias >> "))
        
        if ISBN in self.libros:
            self.libros[ISBN]["Cantidad"] += cantidad
        else:
            self.libros[ISBN] = {
                "Titulo": titulo,
                "Autor": autor,
                "Año": año,
                "Editorial": editorial,
                "Cantidad": cantidad
            }
            self.cantidad += cantidad
            
        input(f"\nLibro agregado: {self.libros[ISBN]["Titulo"]}x{self.libros[ISBN]["Cantidad"]}\nPresione enter para continuar.")
        
    def ConsultarExistencia(self):
        try:
            ISBN = input("Ingrese el ISBN a consultar >> ")
            print(f"\nSe encontro el siguiente resultado: \n\tTitulo:\t\t{self.libros[ISBN]["Titulo"]}\n\tAutor:\t\t{self.libros[ISBN]["Autor"]}\n\tAño:\t\t{self.libros[ISBN]["Año"]}")
            print(f"\tEditorial:\t{self.libros[ISBN]["Editorial"]}\n\tISBN:\t\t{ISBN}\n\tCantidad:\t{self.libros[ISBN]["Cantidad"]}\n")
        except KeyError:
            print("\nNo se encontro registro del ISBN ingresado.")        
        finally:
            input("Presione enter para continuar.")
    
    def RealizarPrestamo(self):
        try:        
            ISBN = input("Ingrese el ISBN a prestar >> ")
            print(f"\nSe encontro el siguiente resultado: \n\tTitulo:\t\t{self.libros[ISBN]["Titulo"]}\n\tAutor:\t\t{self.libros[ISBN]["Autor"]}\n\tAño:\t\t{self.libros[ISBN]["Año"]}")
            print(f"\tEditorial:\t{self.libros[ISBN]["Editorial"]}\n\tISBN:\t\t{ISBN}\n\tCantidad:\t{self.libros[ISBN]["Cantidad"]}\n")
            
            self.libros[ISBN]["Cantidad"] -= 1
            self.cantidad -= 1

            print(f"Se ha prestado el libro {self.libros[ISBN]["Titulo"]}")
            if self.libros[ISBN]["Cantidad"] == 0:
                self.EliminarLibro(ISBN)
        except KeyError:
            print("\nNo se encontro registro del ISBN ingresado.")        
        else:
            input("Presione enter para continuar.")
        
    def EliminarLibro(self, ISBN = None):
        mensaje = False
        if not ISBN:
            mensaje = True 
            ISBN = input("Ingrese el ISBN del libro a eliminar >> ")
        try:
            cantidad = self.libros[ISBN]["Cantidad"]
            del self.libros[ISBN]
            self.cantidad -= cantidad
            
            print("Libro eliminado del catálogo.")

        except KeyError:
            print("El libro no existe en el catálogo.")
        finally:
            if mensaje:     
                input("Presione enter para continuar.")    

#MAIN
biblioteca = Biblioteca()

bucle = True

while(bucle):
    opcion = biblioteca.Menu()

    if  opcion == 1:
        biblioteca.AgregarLibro()
    elif opcion == 2:
        biblioteca.ConsultarExistencia()
    elif opcion == 3:
        biblioteca.RealizarPrestamo()
    elif opcion == 4:
        biblioteca.EliminarLibro()
    elif opcion == 5:
        bucle = False
        print("Fin del programa.")
    elif opcion > 5:
        input("\nEntrada invalida, porfavor ingrese un valor del 1 al 4 \nPresione enter para continuar")
        
    
    
    