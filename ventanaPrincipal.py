# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 05/12/2026
# Ultima modificacion: 05/12/2026
# Version: 3.14.7

import tkinter as tk
from ventanaReportes import VentanaReportes
from ventanaRegistroNacimiento import VentanaRegistroNacimiento
from ventanaArbol import VentanaArbol
from ventanaCertificado import VentanaCertificado

tituloVentana = "Tribunal Supremo de Elecciones"
fuenteTitulo = ("Arial", 18)
fuenteSubtitulo = ("Arial", 9)
anchoBoton = 30
altoBoton = 2
margenHorizontal = 30
margenVertical = 6
margenInferior = 14
margenTitulo = (20, 0)


class VentanaPrincipal:
    """
    Funcionalidad:
    Ventana principal del sistema del TSE muestra el titulo, el total de
    personas registradas y los botones de acceso a cada funcionalidad.
    Entrada:
    - Ninguna
    Salida:
    - Ninguna
    """

    raiz = ""
    listaPersonas = []
    etiquetaTotal = ""

    def __init__(self, pRaiz, pListaPersonas):
        """
        Funcionalidad:
        Crea la ventana principal y sus controles.
        Entrada:
        - pRaiz tk.Tk: Ventana raiz de Tkinter.
        - pListaPersonas(list): Lista de objetos Persona cargados.
        Salida:
        - Ninguna
        """
        self.raiz = pRaiz
        self.listaPersonas = pListaPersonas
        self.raiz.title(tituloVentana)
        self.raiz.resizable(False, False)
        self.raiz.config(pady=margenInferior)
        self.crearTitulo()
        self.crearBotones()

    def crearTitulo(self):
        """
        Funcionalidad:
        Dibuja el titulo y el subtitulo con el contador de personas.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        titulo = tk.Label(self.raiz, text=tituloVentana, font=fuenteTitulo)
        titulo.pack(padx=margenHorizontal, pady=margenTitulo)

        self.etiquetaTotal = tk.Label(self.raiz, font=fuenteSubtitulo)
        self.etiquetaTotal.pack(anchor="e", padx=margenHorizontal)
        self.actualizarTotal()

    def crearBotones(self):
        """
        Funcionalidad:
        Dibuja los 5 botones del menu principal en el orden requerido.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        botones = [
            ("Registrar Nacimiento", self.abrirRegistroNacimiento),
            ("Mostrar Arbol Genealogico", self.abrirArbolGenealogico),
            ("Certificado de Nacimiento", self.abrirCertificado),
            ("Reportes", self.abrirReportes),
            ("Salir", self.salir),
        ]
        for texto, comando in botones:
            boton = tk.Button(self.raiz, text=texto, width=anchoBoton,
                              height=altoBoton, command=comando)
            boton.pack(padx=margenHorizontal, pady=margenVertical)

    def actualizarTotal(self):
        """
        Funcionalidad:
        Refresca el subtitulo con la cantidad actual de personas registradas.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        total = len(self.listaPersonas)
        self.etiquetaTotal.config(text="Total de personas: " + str(total))

    def abrirRegistroNacimiento(self):
        """
        Funcionalidad:
        Abre la ventana de registro de nacimiento y oculta la principal.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        VentanaRegistroNacimiento(self.raiz, self.listaPersonas,
                                  self.actualizarTotal)

    def abrirArbolGenealogico(self):
        """
        Funcionalidad:
        Abre la ventana del arbol genealogico (pendiente).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        VentanaArbol(self.raiz, self.listaPersonas)

    def abrirCertificado(self):
        """
        Funcionalidad:
        Abre la ventana del certificado de nacimiento (pendiente).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        VentanaCertificado(self.raiz, self.listaPersonas)

    def abrirReportes(self):
        """
        Funcionalidad:
        Abre la ventana de reportes y oculta la principal.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        VentanaReportes(self.raiz, self.listaPersonas)

    def salir(self):
        """
        Funcionalidad:
        Cierra la ventana principal y termina el programa.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        self.raiz.destroy()