# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 05/12/2026
# Ultima modificacion: 05/12/2026
# Version: 3.14.7

import tkinter as tk

TITULO_VENTANA = "Reportes"
TEXTO_REGRESAR = "Regresar"
FUENTE_TITULO = ("Arial", 16)
ANCHO_BOTON = 38
ALTO_BOTON = 2
MARGEN_HORIZONTAL = 30
MARGEN_VERTICAL = 6
MARGEN_INFERIOR = 14
MARGEN_TITULO = (20, 10)


class VentanaReportes:
    """
    Funcionalidad:
    Muestra el menu de reportes y esconde la ventana principal mientras
    esta abierto.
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
        Arma la ventana de reportes y esconde la principal.
        Entrada:
        - pRaizPrincipal(tk.Tk): Ventana raiz de la ventana principal.
        - pListaPersonas(list): Lista de objetos Persona cargados.
        Salida:
        - Ninguna
        """
        self.raizPrincipal = pRaizPrincipal
        self.listaPersonas = pListaPersonas
        self.ventana = tk.Toplevel(pRaizPrincipal)
        self.configurarVentana()
        self.raizPrincipal.withdraw()
        self.crearTitulo()
        self.crearBotonesReportes()
        self.crearBoton(TEXTO_REGRESAR, self.regresar)

    def configurarVentana(self):
        """
        Funcionalidad:
        Pone el titulo, el tamano fijo y lo que pasa al cerrar la ventana.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        self.ventana.title(TITULO_VENTANA)
        self.ventana.resizable(False, False)
        self.ventana.config(pady=MARGEN_INFERIOR)
        self.ventana.protocol("WM_DELETE_WINDOW", self.regresar)

    def crearTitulo(self):
        """
        Funcionalidad:
        Muestra el titulo en la parte de arriba.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        titulo = tk.Label(self.ventana, text=TITULO_VENTANA,
                          font=FUENTE_TITULO)
        titulo.pack(padx=MARGEN_HORIZONTAL, pady=MARGEN_TITULO)

    def crearBoton(self, pTexto, pComando):
        """
        Funcionalidad:
        Crea un boton con el mismo estilo que los demas.
        Entrada:
        - pTexto(str): Texto del boton.
        - pComando(callable): Funcion que se ejecuta al presionarlo.
        Salida:
        - Ninguna
        """
        boton = tk.Button(self.ventana, text=pTexto, width=ANCHO_BOTON,
                          height=ALTO_BOTON, command=pComando)
        boton.pack(padx=MARGEN_HORIZONTAL, pady=MARGEN_VERTICAL)

    def crearBotonesReportes(self):
        """
        Funcionalidad:
        Crea un boton por cada uno de los 3 reportes.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        reportes = [
            ("Lista de personas por provincia",
             self.abrirReporteProvincia),
            ("Lista de personas nacidas a partir de...",
             self.abrirReporteAnio),
            ("Lista de personas del mismo hospital",
             self.abrirReporteHospital),
        ]
        for texto, comando in reportes:
            self.crearBoton(texto, comando)

    def abrirReporteProvincia(self):
        """
        Funcionalidad:
        Abrira el reporte de personas por provincia (pendiente).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        # TODO: implementar ventana del reporte por provincia

    def abrirReporteAnio(self):
        """
        Funcionalidad:
        Abrira el reporte de personas nacidas desde un anio (pendiente).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        # TODO: implementar ventana del reporte por año

    def abrirReporteHospital(self):
        """
        Funcionalidad:
        Abrira el reporte de personas del mismo hospital (pendiente).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        # TODO: implementar ventana del reporte por hospital

    def regresar(self):
        """
        Funcionalidad:
        Cierra esta ventana y vuelve a mostrar la principal.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        self.ventana.destroy()
        self.raizPrincipal.deiconify()