# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 25/11/2026
# Ultima modificacion: 25/11/2026
# Version: 0.0

#importaciones necessarias
import tkinter as tk
from tkinter import (ttk, messagebox)

class ventana_login:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.geometry("400x300")
        self.ventana.title("Login")

        #---Frame de arriba
        self.frame_arriba = tk.Frame(self.ventana, bg="grey")
        self.frame_arriba.pack(fill="both", expand=True)

        #Contenido del frame de arriba
        #Usuario---
        tk.Label(self.frame_arriba, text="Usuario", bg="grey").grid(
            row=0, column=0, stick="e", padx=10, pady=10)
        
        self.entry_usuario = tk.Entry(self.frame_arriba)
        self.entry_usuario.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        #Contrasenna---
        tk.Label(self.frame_arriba, text="Contrasenna", bg="grey").grid(
                    row=1, column=0, stick="e", padx=10, pady=10)

        self.entry_contrasenna = tk.Entry(self.frame_arriba)
        self.entry_contrasenna.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        #Estiramiento de los entries activado
        self.frame_arriba.columnconfigure(1, weight=1)

        #---Frame de abajo
        self.frame_abajo = tk.Frame(self.ventana, bg="grey")
        self.frame_abajo.pack(fill="both", expand=True)

        #Los botones
        #Ingresar
        self.btn_ingresar = tk.Button(self.frame_abajo, text="Ingresar", width=12)
        self.btn_ingresar.pack(side="right", expand=True, padx=10, pady=20)
        #Limpiar
        self.btn_limpiar = tk.Button(self.frame_abajo, text="limpiar", width=12)
        self.btn_limpiar.pack(side="left", expand=True, padx=10, pady=20)


    def iniciar(self):
        self.ventana.mainloop()

 #

class ventana_menu_principal:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.geometry("100x100")
        self.ventana.title("Menu principal")

    def iniciar(self):
        self.ventana.mainloop()

#Activacion de prueba

programa = ventana_login()
programa.iniciar()