# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 05/12/2026
# Ultima modificacion: 08/12/2026
# Version: ?

import re
import tkinter as tk
from tkinter import messagebox, ttk

tituloVentana = "Reportes"
textoRegresar = "Regresar"
fuenteTitulo = ("Arial", 16)
anchoBoton = 38
altoBoton = 2
provincias = ["San Jose", "Alajuela", "Cartago", "Heredia",
              "Guanacaste", "Puntarenas", "Limon"]


def escribirHtml(pRuta, pTitulo, pEncabezados, pFilas):
    """
    Funcionalidad:
    Escribe un archivo HTML con una tabla simple.
    Entrada:
    - pRuta(str): Nombre del archivo a crear.
    - pTitulo(str): Titulo del reporte.
    - pEncabezados(list): Titulos de las columnas.
    - pFilas(list): Lista de listas con los datos.
    Salida:
    - Ninguna
    """
    lineas = []
    lineas.append("<!DOCTYPE html>")
    lineas.append("<html lang='es'>")
    lineas.append("<head>")
    lineas.append("<meta charset='utf-8'>")
    lineas.append("<title>" + pTitulo + "</title>")
    lineas.append("<style>")
    lineas.append("table { border-collapse: collapse; }")
    lineas.append("td, th { border: 1px solid black; padding: 6px; }")
    lineas.append("</style>")
    lineas.append("</head>")
    lineas.append("<body>")
    lineas.append("<h1>" + pTitulo + "</h1>")
    lineas.append("<table>")
    lineas.append("<tr>")
    for encabezado in pEncabezados:
        lineas.append("<th>" + encabezado + "</th>")
    lineas.append("</tr>")
    for fila in pFilas:
        lineas.append("<tr>")
        for celda in fila:
            lineas.append("<td>" + str(celda) + "</td>")
        lineas.append("</tr>")
    lineas.append("</table>")
    lineas.append("</body>")
    lineas.append("</html>")
    with open(pRuta, "w", encoding="utf-8") as archivo:
        archivo.write("\n".join(lineas))


def textoProvincia(pProvincia):
    """
    Funcionalidad:
    Quita las tildes a un texto para poder comparar.
    Entrada:
    - pProvincia(str): Texto a limpiar.
    Salida:
    - (str): Texto sin tildes.
    """
    return (pProvincia.replace("á", "a").replace("é", "e")
            .replace("í", "i").replace("ó", "o").replace("ú", "u"))


class VentanaReportes:
    """
    Funcionalidad:
    Menu de reportes con las 3 opciones solicitadas.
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
        Arma el menu de reportes y esconde la principal.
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
        Dibuja los botones del menu de reportes.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        tk.Label(self.ventana, text=tituloVentana,
                 font=fuenteTitulo).pack(pady=10)
        botones = [
            ("Lista de personas por provincia",
             self.abrirPorProvincia),
            ("Lista de personas nacidas a partir de",
             self.abrirPorAnio),
            ("Lista de personas del mismo hospital",
             self.abrirPorHospital),
            (textoRegresar, self.regresar),
        ]
        for texto, comando in botones:
            tk.Button(self.ventana, text=texto, width=anchoBoton,
                      height=altoBoton, command=comando).pack(pady=4)

    def abrirPorProvincia(self):
        """
        Funcionalidad:
        Abre la ventana del reporte por provincia.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        VentanaReporteProvincia(self.ventana, self.listaPersonas)

    def abrirPorAnio(self):
        """
        Funcionalidad:
        Abre la ventana del reporte por anio.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        VentanaReporteAnio(self.ventana, self.listaPersonas)

    def abrirPorHospital(self):
        """
        Funcionalidad:
        Abre la ventana del reporte por hospital (tomo).
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        VentanaReporteHospital(self.ventana, self.listaPersonas)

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


class VentanaReporteProvincia:
    """
    Funcionalidad:
    Reporte de personas por provincia, primero mujeres y luego hombres.
    Entrada:
    - Ninguna
    Salida:
    - Ninguna
    """

    def __init__(self, pPadre, pListaPersonas):
        """
        Funcionalidad:
        Arma la ventana y sus controles.
        Entrada:
        - pPadre(tk.Toplevel): Ventana de reportes.
        - pListaPersonas(list): Lista de objetos Persona.
        Salida:
        - Ninguna
        """
        self.listaPersonas = pListaPersonas
        self.ventana = tk.Toplevel(pPadre)
        self.ventana.title("Personas por provincia")
        self.ventana.protocol("WM_DELETE_WINDOW", self.regresar)
        tk.Label(self.ventana, text="Seleccione la provincia:",
                 font=fuenteTitulo).pack(pady=10)
        self.comboProvincia = ttk.Combobox(self.ventana, values=provincias,
                                           state="readonly")
        self.comboProvincia.pack(pady=5)
        self.comboProvincia.current(0)
        marco = tk.Frame(self.ventana)
        marco.pack(pady=10)
        tk.Button(marco, text="Crear", width=12,
                  command=self.crear).pack(side="left", padx=5)
        tk.Button(marco, text=textoRegresar, width=12,
                  command=self.regresar).pack(side="left", padx=5)

    def crear(self):
        """
        Funcionalidad:
        Genera el HTML con mujeres primero y luego hombres.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        provincia = self.comboProvincia.get()
        mujeres = []
        hombres = []
        for persona in self.listaPersonas:
            if textoProvincia(provincia) in textoProvincia(persona.obtenerUbicacion()):
                fila = [persona.obtenerCedula(),
                        persona.obtenerNombreCompleto(),
                        persona.obtenerFechaNacimiento(),
                        persona.obtenerSexo()]
                if persona.obtenerSexo() == "F":
                    mujeres.append(fila)
                else:
                    hombres.append(fila)
        filas = mujeres + hombres
        escribirHtml("reporte_provincia.html",
                     "Personas de " + provincia,
                     ["Cedula", "Nombre", "Fecha", "Sexo"], filas)
        messagebox.showinfo(
            "Archivo creado",
            "Se genero reporte_provincia.html con exito.",
            parent=self.ventana)

    def regresar(self):
        """
        Funcionalidad:
        Cierra esta ventana.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        self.ventana.destroy()


class VentanaReporteAnio:
    """
    Funcionalidad:
    Reporte de personas nacidas a partir de un anio.
    Entrada:
    - Ninguna
    Salida:
    - Ninguna
    """

    def __init__(self, pPadre, pListaPersonas):
        """
        Funcionalidad:
        Arma la ventana y sus controles.
        Entrada:
        - pPadre(tk.Toplevel): Ventana de reportes.
        - pListaPersonas(list): Lista de objetos Persona.
        Salida:
        - Ninguna
        """
        self.listaPersonas = pListaPersonas
        self.ventana = tk.Toplevel(pPadre)
        self.ventana.title("Personas nacidas a partir de")
        self.ventana.protocol("WM_DELETE_WINDOW", self.regresar)
        tk.Label(self.ventana, text="Digite un anio de 4 digitos:",
                 font=fuenteTitulo).pack(pady=10)
        self.cajaAnio = tk.Entry(self.ventana)
        self.cajaAnio.pack(pady=5)
        marco = tk.Frame(self.ventana)
        marco.pack(pady=10)
        tk.Button(marco, text="Crear", width=12,
                  command=self.crear).pack(side="left", padx=5)
        tk.Button(marco, text=textoRegresar, width=12,
                  command=self.regresar).pack(side="left", padx=5)

    def crear(self):
        """
        Funcionalidad:
        Valida el anio y genera el HTML agrupado por anio.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        anioTexto = self.cajaAnio.get().strip()
        if not re.fullmatch("[0-9]{4}", anioTexto):
            messagebox.showerror(
                "Anio invalido",
                "Debe digitar exactamente 4 numeros.",
                parent=self.ventana)
            return
        anio = int(anioTexto)
        filas = []
        for persona in self.listaPersonas:
            anioPersona = int(persona.obtenerFechaNacimiento().split("/")[2])
            if anioPersona >= anio:
                filas.append([persona.obtenerCedula(),
                              persona.obtenerNombreCompleto(),
                              persona.obtenerFechaNacimiento(),
                              persona.obtenerSexo(),
                              persona.obtenerMadre(),
                              persona.obtenerPadre()])
        filas.sort(key=lambda fila: fila[2].split("/")[2])

        lineas = []
        lineas.append("<!DOCTYPE html>")
        lineas.append("<html lang='es'>")
        lineas.append("<head>")
        lineas.append("<meta charset='utf-8'>")
        lineas.append("<title>Personas nacidas a partir de "
                      + anioTexto + "</title>")
        lineas.append("<style>")
        lineas.append("table { border-collapse: collapse; }")
        lineas.append("td, th { border: 1px solid black; padding: 6px; }")
        lineas.append("</style>")
        lineas.append("</head>")
        lineas.append("<body>")
        lineas.append("<h1>Personas nacidas a partir de "
                      + anioTexto + "</h1>")
        anioActual = ""
        for fila in filas:
            anioFila = fila[2].split("/")[2]
            if anioFila != anioActual:
                if anioActual != "":
                    lineas.append("</table>")
                lineas.append("<h2>" + anioFila + "</h2>")
                lineas.append("<table>")
                lineas.append("<tr><th>Cedula</th><th>Nombre</th>"
                              "<th>Fecha</th><th>Sexo</th>"
                              "<th>Madre</th><th>Padre</th></tr>")
                anioActual = anioFila
            lineas.append("<tr>")
            for celda in fila:
                lineas.append("<td>" + str(celda) + "</td>")
            lineas.append("</tr>")
        if anioActual != "":
            lineas.append("</table>")
        lineas.append("</body>")
        lineas.append("</html>")
        with open("reporte_anio.html", "w", encoding="utf-8") as archivo:
            archivo.write("\n".join(lineas))
        messagebox.showinfo(
            "Archivo creado",
            "Se genero reporte_anio.html con exito.",
            parent=self.ventana)

    def regresar(self):
        """
        Funcionalidad:
        Cierra esta ventana.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        self.ventana.destroy()


class VentanaReporteHospital:
    """
    Funcionalidad:
    Reporte de personas del mismo hospital (tomo), hombres primero.
    Entrada:
    - Ninguna
    Salida:
    - Ninguna
    """

    def __init__(self, pPadre, pListaPersonas):
        """
        Funcionalidad:
        Arma la ventana y llena el combo con los tomos unicos.
        Entrada:
        - pPadre(tk.Toplevel): Ventana de reportes.
        - pListaPersonas(list): Lista de objetos Persona.
        Salida:
        - Ninguna
        """
        self.listaPersonas = pListaPersonas
        self.ventana = tk.Toplevel(pPadre)
        self.ventana.title("Personas del mismo hospital")
        self.ventana.protocol("WM_DELETE_WINDOW", self.regresar)
        tk.Label(self.ventana, text="Hospitales:",
                 font=fuenteTitulo).pack(pady=10)
        self.comboTomo = ttk.Combobox(self.ventana, state="readonly")
        self.comboTomo.pack(pady=5)
        self.cargarTomos()
        marco = tk.Frame(self.ventana)
        marco.pack(pady=10)
        tk.Button(marco, text="Crear", width=12,
                  command=self.crear).pack(side="left", padx=5)
        tk.Button(marco, text=textoRegresar, width=12,
                  command=self.regresar).pack(side="left", padx=5)

    def cargarTomos(self):
        """
        Funcionalidad:
        Obtiene los tomos sin repetir y los pone en el combo.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        tomos = []
        for persona in self.listaPersonas:
            tomo = persona.obtenerCedula().split("-")[1]
            if tomo not in tomos:
                tomos.append(tomo)
        tomos.sort()
        self.comboTomo.config(values=tomos)
        if tomos:
            self.comboTomo.current(0)

    def crear(self):
        """
        Funcionalidad:
        Genera el HTML con hombres primero y luego mujeres.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        tomo = self.comboTomo.get()
        if tomo == "":
            messagebox.showerror("Sin seleccion",
                                 "Debe seleccionar un tomo.",
                                 parent=self.ventana)
            return
        hombres = []
        mujeres = []
        for persona in self.listaPersonas:
            if persona.obtenerCedula().split("-")[1] == tomo:
                fila = [persona.obtenerCedula(),
                        persona.obtenerNombreCompleto(),
                        persona.obtenerFechaNacimiento(),
                        persona.obtenerSexo(),
                        persona.obtenerMadre(),
                        persona.obtenerPadre()]
                if persona.obtenerSexo() == "M":
                    hombres.append(fila)
                else:
                    mujeres.append(fila)
        filas = hombres + mujeres
        escribirHtml("reporte_hospital.html",
                     "Personas del hospital tomo " + tomo,
                     ["Cedula", "Nombre", "Fecha", "Sexo",
                      "Madre", "Padre"], filas)
        messagebox.showinfo(
            "Archivo creado",
            "Se genero reporte_hospital.html con exito.",
            parent=self.ventana)

    def regresar(self):
        """
        Funcionalidad:
        Cierra esta ventana.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        self.ventana.destroy()