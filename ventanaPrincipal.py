# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 05/12/2026
# Ultima modificacion: 05/12/2026
# Version: 3.14.7

import tkinter as tk
from ventanaReportes import VentanaReportes

TITULO_VENTANA = "Tribunal Supremo de Elecciones"
FUENTE_TITULO = ("Arial", 18)
FUENTE_SUBTITULO = ("Arial", 9)
ANCHO_BOTON = 30
ALTO_BOTON = 2
MARGEN_HORIZONTAL = 30
MARGEN_VERTICAL = 6
MARGEN_INFERIOR = 14
MARGEN_TITULO = (20, 0)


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
        self.raiz.title(TITULO_VENTANA)
        self.raiz.resizable(False, False)
        self.raiz.config(pady=MARGEN_INFERIOR)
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
        titulo = tk.Label(self.raiz, text=TITULO_VENTANA, font=FUENTE_TITULO)
        titulo.pack(padx=MARGEN_HORIZONTAL, pady=MARGEN_TITULO)

        self.etiquetaTotal = tk.Label(self.raiz, font=FUENTE_SUBTITULO)
        self.etiquetaTotal.pack(anchor="e", padx=MARGEN_HORIZONTAL)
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
            boton = tk.Button(self.raiz, text=texto, width=ANCHO_BOTON,
                              height=ALTO_BOTON, command=comando)
            boton.pack(padx=MARGEN_HORIZONTAL, pady=MARGEN_VERTICAL)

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
        Abre la ventana de registro de nacimiento (pendiente).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        # TODO: implementar ventana de registro de nacimiento

    def abrirArbolGenealogico(self):
        """
        Funcionalidad:
        Abre la ventana del arbol genealogico (pendiente).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        # TODO: implementar ventana del arbol genealogico

    def abrirCertificado(self):
        """
        Funcionalidad:
        Abre la ventana del certificado de nacimiento (pendiente).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        # TODO: implementar ventana del certificado de nacimiento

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