# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 08/12/2026
# Ultima modificacion: 08/12/2026
# Version: ?

import tkinter as tk
from tkinter import messagebox, ttk

tituloVentana = "Mostrar Arbol Genealogico"
fuenteTitulo = ("Arial", 14)
anchoCombo = 40
anchoBoton = 12


class VentanaArbol:
    """
    Funcionalidad:
    Muestra los padres registrados de la persona seleccionada.
    Entrada:
    - Ninguna
    Salida:
    - Ninguna
    """

    raizPrincipal = ""
    listaPersonas = []
    ventana = ""

    def __init__(self, pRaizPrincipal, pListaPersonas):
        """
        Funcionalidad:
        Arma la ventana y esconde la principal.
        Entrada:
        - pRaizPrincipal(tk.Tk): Ventana raiz de la ventana principal.
        - pListaPersonas(list): Lista de objetos Persona.
        Salida:
        - Ninguna
        """
        self.raizPrincipal = pRaizPrincipal
        self.listaPersonas = pListaPersonas
        self.ventana = tk.Toplevel(pRaizPrincipal)
        self.ventana.title(tituloVentana)
        self.ventana.resizable(False, False)
        self.ventana.protocol("WM_DELETE_WINDOW", self.regresar)
        self.raizPrincipal.withdraw()
        self.crearControles()

    def crearControles(self):
        """
        Funcionalidad:
        Dibuja titulo, combo de personas, botones y area de resultado.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        tk.Label(self.ventana, text=tituloVentana,
                 font=fuenteTitulo).pack(pady=10)

        marco = tk.Frame(self.ventana)
        marco.pack(padx=10, pady=5)
        tk.Label(marco, text="Persona:").pack(side="left")
        self.comboPersona = ttk.Combobox(marco, width=anchoCombo,
                                         state="readonly")
        self.comboPersona.pack(side="left", padx=5)
        self.cargarPersonas()

        marcoBotones = tk.Frame(self.ventana)
        marcoBotones.pack(pady=10)
        tk.Button(marcoBotones, text="Mostrar", width=anchoBoton,
                  command=self.mostrar).pack(side="left", padx=5)
        tk.Button(marcoBotones, text="Limpiar", width=anchoBoton,
                  command=self.limpiar).pack(side="left", padx=5)
        tk.Button(marcoBotones, text="Regresar", width=anchoBoton,
                  command=self.regresar).pack(side="left", padx=5)

        tk.Label(self.ventana, text="Resultado de la busqueda:").pack(
            anchor="w", padx=10)
        self.areaResultado = tk.Frame(self.ventana)
        self.areaResultado.pack(padx=10, pady=10)

    def cargarPersonas(self):
        """
        Funcionalidad:
        Llena el combo con todas las personas registradas.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        textos = []
        for persona in self.listaPersonas:
            textos.append(persona.obtenerCedula() + " "
                          + persona.obtenerNombreCompleto())
        self.comboPersona.config(values=textos)
        if textos:
            self.comboPersona.current(0)

    def mostrar(self):
        """
        Funcionalidad:
        Muestra en pantalla el nombre del padre y de la madre.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        indice = self.comboPersona.current()
        if indice < 0:
            messagebox.showerror("Sin seleccion",
                                 "Debe seleccionar una persona.",
                                 parent=self.ventana)
            return
        persona = self.listaPersonas[indice]
        self.limpiarResultado()

        tk.Label(self.areaResultado,
                 text=persona.obtenerNombreCompleto(),
                 borderwidth=1, relief="solid",
                 padx=10, pady=5).grid(row=2, column=1, pady=5)

        padre = persona.obtenerPadre()
        madre = persona.obtenerMadre()
        if padre == "":
            padre = "Sin padre registrado"
        if madre == "":
            madre = "Sin madre registrada"

        tk.Label(self.areaResultado, text=padre,
                 borderwidth=1, relief="solid",
                 padx=10, pady=5).grid(row=0, column=0, padx=10)
        tk.Label(self.areaResultado, text=madre,
                 borderwidth=1, relief="solid",
                 padx=10, pady=5).grid(row=0, column=2, padx=10)

    def limpiarResultado(self):
        """
        Funcionalidad:
        Borra el contenido del area de resultado.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        for widget in self.areaResultado.winfo_children():
            widget.destroy()

    def limpiar(self):
        """
        Funcionalidad:
        Vacia la seleccion y el resultado.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        if self.comboPersona["values"]:
            self.comboPersona.current(0)
        self.limpiarResultado()

    def regresar(self):
        """
        Funcionalidad:
        Cierra la ventana y muestra la principal.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        self.ventana.destroy()
        self.raizPrincipal.deiconify()
