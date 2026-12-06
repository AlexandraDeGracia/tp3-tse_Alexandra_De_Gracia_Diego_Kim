# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creación: 24/11/2026
# Última modificación: 05/12/2026
# Version: 3.14.7

import tkinter as tk
from archivos import cargarPersonas
from registroUsuario import VentanaRegistro
from ventanaPrincipal import VentanaPrincipal


def abrirVentanaPrincipal(pListaPersonas):
    """
    Funcionalidad:
    Abre la ventana principal.
    Entrada:
    - pListaPersonas(list): Lista de objetos Persona cargados.
    Salida:
    - Ninguna
    """
    raizPrincipal = tk.Tk()
    VentanaPrincipal(raizPrincipal, pListaPersonas)
    raizPrincipal.mainloop()


# Programa Principal
listaPersonas = cargarPersonas()

raizregistro = tk.Tk()
ventanaRegistro = VentanaRegistro(raizregistro)
raizregistro.mainloop()

if ventanaRegistro.accesoConcedido:
    abrirVentanaPrincipal(listaPersonas)