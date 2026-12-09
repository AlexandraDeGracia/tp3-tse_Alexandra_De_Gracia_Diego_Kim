# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 07/12/2026
# Ultima modificacion: 08/12/2026
# Version: ?

import re
import tkinter as tk
from tkinter import messagebox

tituloVentana = "Certificado de Nacimiento"
fuenteTitulo = ("Arial", 14)
anchoCaja = 30
anchoBoton = 12
patronCedula = "[1-7]-[0-9]{4}-[0-9]{4}"
rutaHtml = "certificado.html"
rutaXml = "certificado.xml"


def validarCedula(pCedula):
    """
    Funcionalidad:
    Verifica con expresion regular el formato P-TTTT-AAAA.
    Entrada:
    - pCedula(str): Cedula digitada.
    Salida:
    - (bool): True si es valida, False si no.
    """
    return bool(re.fullmatch(patronCedula, pCedula))


def buscarPersona(pListaPersonas, pCedula):
    """
    Funcionalidad:
    Busca una persona por cedula en la lista.
    Entrada:
    - pListaPersonas(list): Lista de objetos Persona.
    - pCedula(str): Cedula a buscar.
    Salida:
    - (Persona): Persona encontrada o None.
    """
    for persona in pListaPersonas:
        if persona.obtenerCedula() == pCedula:
            return persona
    return None


def sexoTexto(pSexo):
    """
    Funcionalidad:
    Convierte "M" o "F" en texto legible.
    Entrada:
    - pSexo(str): Sexo de la persona.
    Salida:
    - (str): Texto del sexo.
    """
    if pSexo == "M":
        return "Masculino"
    return "Femenino"


def crearHtml(pPersona):
    """
    Funcionalidad:
    Genera el archivo certificado.html con los datos de la persona.
    Entrada:
    - pPersona(Persona): Persona del certificado.
    Salida:
    - Ninguna
    """
    partesCedula = pPersona.obtenerCedula().split("-")
    tomo = partesCedula[1]
    asiento = partesCedula[2]
    lineas = []
    lineas.append("<!DOCTYPE html>")
    lineas.append("<html lang='es'>")
    lineas.append("<head>")
    lineas.append("<meta charset='utf-8'>")
    lineas.append("<title>Certificado de Nacimiento</title>")
    lineas.append("<style>")
    lineas.append("table { border-collapse: collapse; width: 600px; }")
    lineas.append("td { border: 1px solid black; padding: 6px; }")
    lineas.append("</style>")
    lineas.append("</head>")
    lineas.append("<body>")
    lineas.append("<table>")
    lineas.append("<tr><td colspan='2'><b>Certificado de Nacimiento</b></td></tr>")
    lineas.append("<tr><td>Al tomo:</td><td>" + tomo + "</td></tr>")
    lineas.append("<tr><td>Asiento:</td><td>" + asiento + "</td></tr>")
    lineas.append("<tr><td>Cita:</td><td>" + pPersona.obtenerCedula()
                  + "</td></tr>")
    lineas.append("<tr><td>Dice que:</td><td>"
                  + pPersona.obtenerNombreCompleto() + "</td></tr>")
    lineas.append("<tr><td>Sexo:</td><td>"
                  + sexoTexto(pPersona.obtenerSexo()) + "</td></tr>")
    lineas.append("<tr><td>Nacio en:</td><td>"
                  + pPersona.obtenerUbicacion() + "</td></tr>")
    lineas.append("<tr><td>El dia:</td><td>"
                  + pPersona.obtenerFechaNacimiento() + "</td></tr>")
    lineas.append("<tr><td>Padre:</td><td>" + pPersona.obtenerPadre()
                  + "</td></tr>")
    lineas.append("<tr><td>Nacionalidad:</td><td>"
                  + pPersona.obtenerNacionalidadPadre() + "</td></tr>")
    lineas.append("<tr><td>Madre:</td><td>" + pPersona.obtenerMadre()
                  + "</td></tr>")
    lineas.append("<tr><td>Nacionalidad:</td><td>"
                  + pPersona.obtenerNacionalidadMadre() + "</td></tr>")
    lineas.append("</table>")
    lineas.append("</body>")
    lineas.append("</html>")
    with open(rutaHtml, "w", encoding="utf-8") as archivo:
        archivo.write("\n".join(lineas))


def crearXml(pPersona):
    """
    Funcionalidad:
    Genera el archivo certificado.xml con los datos de la persona.
    Entrada:
    - pPersona(Persona): Persona del certificado.
    Salida:
    - Ninguna
    """
    partesCedula = pPersona.obtenerCedula().split("-")
    lineas = []
    lineas.append("<?xml version='1.0' encoding='utf-8'?>")
    lineas.append("<certificado>")
    lineas.append("  <tomo>" + partesCedula[1] + "</tomo>")
    lineas.append("  <asiento>" + partesCedula[2] + "</asiento>")
    lineas.append("  <cita>" + pPersona.obtenerCedula() + "</cita>")
    lineas.append("  <nombre>" + pPersona.obtenerNombreCompleto()
                  + "</nombre>")
    lineas.append("  <sexo>" + sexoTexto(pPersona.obtenerSexo())
                  + "</sexo>")
    lineas.append("  <ubicacion>" + pPersona.obtenerUbicacion()
                  + "</ubicacion>")
    lineas.append("  <fecha>" + pPersona.obtenerFechaNacimiento()
                  + "</fecha>")
    lineas.append("  <padre>" + pPersona.obtenerPadre() + "</padre>")
    lineas.append("  <nacionalidadPadre>"
                  + pPersona.obtenerNacionalidadPadre()
                  + "</nacionalidadPadre>")
    lineas.append("  <madre>" + pPersona.obtenerMadre() + "</madre>")
    lineas.append("  <nacionalidadMadre>"
                  + pPersona.obtenerNacionalidadMadre()
                  + "</nacionalidadMadre>")
    lineas.append("</certificado>")
    with open(rutaXml, "w", encoding="utf-8") as archivo:
        archivo.write("\n".join(lineas))


class VentanaCertificado:
    """
    Funcionalidad:
    Pide una cedula, valida, busca la persona y genera HTML y XML.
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
        - pRaizPrincipal(tk.Tk): Ventana raiz.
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
        Dibuja titulo, caja de cedula y botones.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        tk.Label(self.ventana, text=tituloVentana,
                 font=fuenteTitulo).pack(pady=10)
        marco = tk.Frame(self.ventana)
        marco.pack(pady=5)
        tk.Label(marco, text="Cedula:").pack(side="left")
        self.cajaCedula = tk.Entry(marco, width=anchoCaja)
        self.cajaCedula.pack(side="left", padx=5)

        marcoBotones = tk.Frame(self.ventana)
        marcoBotones.pack(pady=10)
        tk.Button(marcoBotones, text="Crear", width=anchoBoton,
                  command=self.crear).pack(side="left", padx=5)
        tk.Button(marcoBotones, text="Regresar", width=anchoBoton,
                  command=self.regresar).pack(side="left", padx=5)

    def crear(self):
        """
        Funcionalidad:
        Valida la cedula, busca la persona y genera los archivos.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        cedula = self.cajaCedula.get().strip()
        if not validarCedula(cedula):
            messagebox.showerror(
                "Cedula invalida",
                "La cedula debe tener el formato P-TTTT-AAAA.",
                parent=self.ventana)
            return
        persona = buscarPersona(self.listaPersonas, cedula)
        if persona is None:
            messagebox.showerror("No existe",
                                 "No hay persona con esa cedula.",
                                 parent=self.ventana)
            return
        crearHtml(persona)
        crearXml(persona)
        messagebox.showinfo(
            "Archivos creados",
            "Se generaron certificado.html y certificado.xml.",
            parent=self.ventana)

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