# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creación: 24/11/2026
# Última modificación: 24/11/2026
# Versión: 1.2

import tkinter as tk 
from archivos import cargarPersonas
from registroUsuario import VentanaRegistro

def abrirVentanaPrincipal(pListaPersonas):
    """
    Funcionalidad:
    Abre la ventana principal. 
    Entrada:
    - pListaPersonas(list): Lista de objetos Persona cargados.
    Salida:
    - Ninguna
    """
    print("Acceso concedido total de personas:", len(pListaPersonas))


# Programa Principal
listaPersonas = cargarPersonas()

raizregistro = tk.Tk()
ventanaRegistro = VentanaRegistro(raizregistro)
raizregistro.mainloop()

if ventanaRegistro.accesoConcedido:
    abrirVentanaPrincipal(listaPersonas)