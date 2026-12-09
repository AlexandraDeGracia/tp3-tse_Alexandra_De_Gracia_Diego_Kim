# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 06/12/2026
# Ultima modificacion: 06/12/2026
# Version: 3.14.7

import json
import re
import requests
import tkinter as tk
from tkinter import messagebox, ttk
from archivos import guardarPersonas
from clases import Persona

tituloVentana = "Registro de Nacimiento"
tituloFormulario = "Datos de la nueva persona"
fuenteTitulo = ("Arial", 14)
anchoCaja = 32
anchoCombo = 29
anchoCajaProvincia = 3
anchoCajaTomoAsiento = 6
anchoBoton = 12
margenHorizontal = 10
margenVertical = 5
margenTitulo = (20, 10)
separacion = 5

urlBase = "https://ubicaciones.paginasweb.cr"
rutaRespaldo = "ubicaciones.json"
formatoCedula = "[1-7]-[0-9]{4}-[0-9]{4}"
nacionalidades = ["Costarricense", "Nicaragüense", "Estadounidense",
                  "Canadiense", "Otra"]
estadoLectura = "readonly"
estadoDeshabilitado = "disabled"
sexoMasculino = "M"
sexoFemenino = "F"

anioMinimo = 1900
anioMaximo = 2026
anioInicial = 2018
cantidadMeses = 12
mesFebrero = 2
mesesCortos = (4, 6, 9, 11)
diasMesLargo = 31
diasMesCorto = 30
diasFebrero = 28
diasFebreroBisiesto = 29


def validarCedula(pCedula):
    """
    Funcionalidad: Verifica que la cedula tenga el formato P-TTTT-AAAA.
    Entrada: pCedula: Cedula armada con las tres cajas de texto.
    Salida: True si el formato es valido, False si no.
    """
    return bool(re.fullmatch(formatoCedula, pCedula))


def consultarServicio(pRuta):
    """
    Funcionalidad: Consulta el servicio de division territorial.
    Entrada: pRuta: Ruta de la consulta, ej. "/provincias.json".
    Salida: : Diccionario {id: nombre} devuelto por el servicio.
    """
    respuesta = requests.get(urlBase + pRuta)
    respuesta.raise_for_status()
    return respuesta.json()


def leerRespaldo(pSeccion, pClave):
    """
    Funcionalidad: Lee los datos de respaldo del archivo ubicaciones.json.
    Entrada:
    - pSeccion: "provincias", "cantones" o "distritos".
    - pClave: Clave dentro de la seccion ("" para provincias).
    Salida: datos: Diccionario {id: nombre}. Vacio si falla.
    """
    try:
        with open(rutaRespaldo, "r", encoding="utf-8") as archivoJson:
            datos = json.load(archivoJson)[pSeccion]
        if pClave != "":
            datos = datos[pClave]
        return datos
    except (OSError, ValueError, KeyError):
        return {}


def esBisiesto(pAnio):
    """
    Funcionalidad: Verifica si un anio es bisiesto.
    Entrada: Años a revisar.
    Salida: True si es bisiesto, False si no.
    """
    if pAnio % 400 == 0:
        return True
    if pAnio % 100 == 0:
        return False
    return pAnio % 4 == 0


def validarFecha(pDia, pMes, pAnio):
    """
    Funcionalidad: Verifica que el dia exista en el mes y anio elegidos.
    Entrada: pDia, pMes, pAnio: Fecha elegida.
    Salida: True si la fecha existe, False si no.
    """
    diasMaximos = diasMesLargo
    if pMes in mesesCortos:
        diasMaximos = diasMesCorto
    if pMes == mesFebrero:
        diasMaximos = diasFebrero
        if esBisiesto(pAnio):
            diasMaximos = diasFebreroBisiesto
    return pDia <= diasMaximos


def invertirDiccionario(pDatos):
    """
    Funcionalidad: Cambia un diccionario {id: nombre} a {nombre: id}.
    Entrada: pDatos: Diccionario {id: nombre}.
    Salida: Diccionario {nombre: id}.
    """
    invertido = {}
    for identificador, nombre in pDatos.items():
        invertido[nombre] = identificador
    return invertido


def filtrarPorSexo(pPersonas, pSexo):
    """
    Funcionalidad: Obtiene las personas que tienen el sexo indicado.
    Entrada:
    - pPersonas: Lista de objetos Persona.
    - pSexo: "M" o "F".
    Salida: Personas con ese sexo.
    """
    resultado = []
    for persona in pPersonas:
        if persona.obtenerSexo() == pSexo:
            resultado.append(persona)
    return resultado


def describirPersonas(pPersonas):
    """
    Funcionalidad: Arma el texto "cedula nombre completo" de cada persona.
    Entrada: pPersonas : Lista de objetos Persona.
    Salida: Textos para mostrar en una caja de seleccion.
    """
    textos = []
    for persona in pPersonas:
        textos.append(persona.obtenerCedula() + " "
                      + persona.obtenerNombreCompleto())
    return textos


class VentanaRegistroNacimiento:
    """
    Funcionalidad: Ventana para registrar el nacimiento de una persona.
    Esconde la ventana principal mientras esta abierta.
    """

    raizPrincipal = ""
    listaPersonas = []
    actualizarTotal = ""
    ventana = ""
    usaRespaldo = False
    idsProvincias = {}
    idsCantones = {}
    padres = []
    madres = []

    def __init__(self, pRaizPrincipal, pListaPersonas, pActualizarTotal):
        """
        Funcionalidad: Arma la ventana de registro y esconde la principal.
        Entrada:
        - pRaizPrincipal: Ventana raiz de la ventana principal.
        - pListaPersonas: Lista de objetos Persona cargados.
        - pActualizarTotal: Funcion que refresca el total de personas.
        Salida: Ninguna
        """
        self.raizPrincipal = pRaizPrincipal
        self.listaPersonas = pListaPersonas
        self.actualizarTotal = pActualizarTotal
        self.usaRespaldo = False
        self.idsProvincias = {}
        self.idsCantones = {}
        self.ventana = tk.Toplevel(pRaizPrincipal)
        self.ventana.title(tituloVentana)
        self.ventana.resizable(False, False)
        self.ventana.protocol("WM_DELETE_WINDOW", self.regresar)
        self.raizPrincipal.withdraw()
        self.crearFormulario()
        self.cargarPadres()
        self.cargarProvincias()

    def crearFormulario(self):
        """
        Funcionalidad: Dibuja todos los controles del formulario en orden.
        Entrada: Ninguna
        Salida: Ninguna
        """
        titulo = tk.Label(self.ventana, text=tituloFormulario,
                          font=fuenteTitulo)
        titulo.grid(row=0, column=0, columnspan=2, pady=margenTitulo)
        self.crearCampoCita()
        self.crearCamposNombre()
        self.crearCampoSexo()
        self.crearCamposUbicacion()
        self.crearCamposFecha()
        self.crearCamposPadres()
        self.crearBotones()

    def crearEtiqueta(self, pTexto, pFila):
        """
        Funcionalidad: Crea la etiqueta de un campo (columna izquierda).
        Entrada: pTexto: Texto. pFila: Fila de la cuadricula.
        Salida: Ninguna
        """
        etiqueta = tk.Label(self.ventana, text=pTexto)
        etiqueta.grid(row=pFila, column=0, padx=margenHorizontal,
                      pady=margenVertical, sticky="e")

    def ubicar(self, pControl, pFila):
        """
        Funcionalidad: Coloca un control en la columna derecha.
        Entrada: pControl: Control a colocar. pFila: Fila.
        Salida: Ninguna
        """
        pControl.grid(row=pFila, column=1, padx=margenHorizontal,
                      pady=margenVertical, sticky="w")

    def crearCaja(self, pFila):
        """
        Funcionalidad: Crea una caja de texto en la columna derecha.
        Entrada: pFila: Fila de la cuadricula.
        Salida: caja: Caja de texto creada.
        """
        caja = tk.Entry(self.ventana, width=anchoCaja)
        self.ubicar(caja, pFila)
        return caja

    def crearCombo(self, pFila, pValores, pEstado):
        """
        Funcionalidad: Crea una caja de seleccion en la columna derecha.
        Entrada:
        - pFila: Fila de la cuadricula.
        - pValores: Valores de la lista.
        - pEstado: "readonly" .
        Salida: combo: Caja de seleccion creada.
        """
        combo = ttk.Combobox(self.ventana, width=anchoCombo,
                             values=pValores, state=pEstado)
        self.ubicar(combo, pFila)
        return combo

    def crearCampoCita(self):
        """
        Funcionalidad: Crea las tres cajas de la cita (P - TTTT - AAAA).
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.crearEtiqueta("Cita:", 1)
        marco = tk.Frame(self.ventana)
        self.ubicar(marco, 1)
        self.cajaProvinciaCita = tk.Entry(marco, width=anchoCajaProvincia)
        self.cajaProvinciaCita.pack(side="left")
        tk.Label(marco, text="-").pack(side="left", padx=separacion)
        self.cajaTomo = tk.Entry(marco, width=anchoCajaTomoAsiento)
        self.cajaTomo.pack(side="left")
        tk.Label(marco, text="-").pack(side="left", padx=separacion)
        self.cajaAsiento = tk.Entry(marco, width=anchoCajaTomoAsiento)
        self.cajaAsiento.pack(side="left")

    def crearCamposNombre(self):
        """
        Funcionalidad: Crea las cajas de texto de nombre y apellidos.
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.crearEtiqueta("Nombre:", 2)
        self.cajaNombre = self.crearCaja(2)
        self.crearEtiqueta("Apellidos:", 3)
        self.cajaApellidos = self.crearCaja(3)

    def crearCampoSexo(self):
        """
        Funcionalidad: Crea los botones de radio de sexo (excluyentes).
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.crearEtiqueta("Sexo:", 4)
        self.variableSexo = tk.StringVar(value=sexoMasculino)
        marco = tk.Frame(self.ventana)
        self.ubicar(marco, 4)
        tk.Radiobutton(marco, text="Masculino", value=sexoMasculino,
                       variable=self.variableSexo).pack(side="left")
        tk.Radiobutton(marco, text="Femenino", value=sexoFemenino,
                       variable=self.variableSexo).pack(side="left",
                                                        padx=separacion)

    def crearCamposUbicacion(self):
        """
        Funcionalidad: Crea provincia, canton y distrito en cascada. Canton
        y distrito empiezan deshabilitados.
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.crearEtiqueta("Provincia:", 5)
        self.comboProvincia = self.crearCombo(5, [], estadoLectura)
        self.comboProvincia.bind("<<ComboboxSelected>>",
                                 self.alSeleccionarProvincia)
        self.crearEtiqueta("Cantón:", 6)
        self.comboCanton = self.crearCombo(6, [], estadoDeshabilitado)
        self.comboCanton.bind("<<ComboboxSelected>>",
                              self.alSeleccionarCanton)
        self.crearEtiqueta("Distrito:", 7)
        self.comboDistrito = self.crearCombo(7, [], estadoDeshabilitado)

    def crearCamposFecha(self):
        """
        Funcionalidad: Crea las cajas de seleccion de dia, mes y anio.
        Entrada: Ninguna
        Salida: Ninguna
        """
        dias = list(range(1, diasMesLargo + 1))
        meses = list(range(1, cantidadMeses + 1))
        anios = list(range(anioMaximo, anioMinimo - 1, -1))
        self.crearEtiqueta("Día:", 8)
        self.comboDia = self.crearCombo(8, dias, estadoLectura)
        self.crearEtiqueta("Mes:", 9)
        self.comboMes = self.crearCombo(9, meses, estadoLectura)
        self.crearEtiqueta("Año:", 10)
        self.comboAnio = self.crearCombo(10, anios, estadoLectura)
        self.reiniciarFecha()

    def crearCamposPadres(self):
        """
        Funcionalidad: Crea padre y madre, cada uno con su nacionalidad.
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.crearEtiqueta("Padre:", 11)
        self.comboPadre = self.crearCombo(11, [], estadoLectura)
        self.crearEtiqueta("Nacionalidad:", 12)
        self.comboNacionalidadPadre = self.crearCombo(
            12, nacionalidades, estadoLectura)
        self.crearEtiqueta("Madre:", 13)
        self.comboMadre = self.crearCombo(13, [], estadoLectura)
        self.crearEtiqueta("Nacionalidad:", 14)
        self.comboNacionalidadMadre = self.crearCombo(
            14, nacionalidades, estadoLectura)

    def crearBotones(self):
        """
        Funcionalidad: Crea los botones Registrar, Limpiar y Regresar.
        Entrada: Ninguna
        Salida: Ninguna
        """
        marco = tk.Frame(self.ventana)
        marco.grid(row=15, column=0, columnspan=2, pady=margenTitulo)
        botones = [("Registrar", self.registrar),
                   ("Limpiar", self.limpiar),
                   ("Regresar", self.regresar)]
        for texto, comando in botones:
            tk.Button(marco, text=texto, width=anchoBoton,
                      command=comando).pack(side="left", padx=separacion)

    def consultarConRespaldo(self, pRuta, pSeccion, pClave):
        """
        Funcionalidad: Consulta el servicio. Si no responde, avisa al
        usuario y usa el archivo local de respaldo sin cerrar la aplicacion.
        Entrada:
        - pRuta: Ruta de la consulta al servicio.
        - pSeccion, pClave: Ubicacion de los datos en el respaldo.
        Salida: datos: Diccionario {id: nombre}. Vacio si no hay datos.
        """
        if not self.usaRespaldo:
            try:
                return consultarServicio(pRuta)
            except (requests.RequestException, ValueError):
                self.usaRespaldo = True
                messagebox.showwarning(
                    "Servicio no disponible",
                    "No se pudo conectar con el servicio de ubicaciones.\n"
                    "Se usarán los datos del archivo local ubicaciones.json.",
                    parent=self.ventana)
        datos = leerRespaldo(pSeccion, pClave)
        if not datos:
            messagebox.showerror("Sin datos",
                                 "No se pudieron obtener las ubicaciones.",
                                 parent=self.ventana)
        return datos

    def cargarProvincias(self):
        """
        Funcionalidad: Llena la caja de provincias al abrir la ventana.
        Entrada: Ninguna
        Salida: Ninguna
        """
        datos = self.consultarConRespaldo("/provincias.json",
                                          "provincias", "")
        self.idsProvincias = invertirDiccionario(datos)
        self.comboProvincia.config(values=list(self.idsProvincias))

    def reiniciarCombo(self, pCombo):
        """
        Funcionalidad: Vacia una caja de seleccion y la deshabilita.
        Entrada: pCombo: Caja que se vacia.
        Salida: Ninguna
        """
        pCombo.set("")
        pCombo.config(values=[], state=estadoDeshabilitado)

    def alSeleccionarProvincia(self, pEvento):
        """
        Funcionalidad: Vacia canton y distrito y llena los cantones.
        Entrada: pEvento: Evento de seleccion.
        Salida: Ninguna
        """
        self.reiniciarCombo(self.comboCanton)
        self.reiniciarCombo(self.comboDistrito)
        idProvincia = self.idsProvincias[self.comboProvincia.get()]
        datos = self.consultarConRespaldo(
            "/provincia/" + idProvincia + "/cantones.json",
            "cantones", idProvincia)
        self.idsCantones = invertirDiccionario(datos)
        if datos:
            self.comboCanton.config(values=list(self.idsCantones),
                                    state=estadoLectura)

    def alSeleccionarCanton(self, pEvento):
        """
        Funcionalidad: Vacia el distrito y llena los distritos del canton.
        Entrada: pEvento: Evento de seleccion.
        Salida: Ninguna
        """
        self.reiniciarCombo(self.comboDistrito)
        idProvincia = self.idsProvincias[self.comboProvincia.get()]
        idCanton = self.idsCantones[self.comboCanton.get()]
        datos = self.consultarConRespaldo(
            "/provincia/" + idProvincia + "/canton/" + idCanton
            + "/distritos.json", "distritos", idProvincia + "-" + idCanton)
        if datos:
            self.comboDistrito.config(values=list(datos.values()),
                                      state=estadoLectura)

    def cargarPadres(self):
        """
        Funcionalidad: Llena padre con los hombres y madre con las mujeres
        de la lista, y deja seleccionado el primero de cada una.
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.padres = filtrarPorSexo(self.listaPersonas, sexoMasculino)
        self.madres = filtrarPorSexo(self.listaPersonas, sexoFemenino)
        self.comboPadre.config(values=describirPersonas(self.padres))
        self.comboMadre.config(values=describirPersonas(self.madres))
        self.comboPadre.current(0)
        self.comboMadre.current(0)

    def reiniciarFecha(self):
        """
        Funcionalidad: Deja la fecha en 1, 1 y el anio inicial.
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.comboDia.current(0)
        self.comboMes.current(0)
        self.comboAnio.set(anioInicial)

    def obtenerCedula(self):
        """
        Funcionalidad: Une las tres cajas de la cita en una sola cedula.
        Entrada: Ninguna
        Salida: Cedula en formato P-TTTT-AAAA.
        """
        return (self.cajaProvinciaCita.get().strip() + "-"
                + self.cajaTomo.get().strip() + "-"
                + self.cajaAsiento.get().strip())

    def existeCedula(self, pCedula):
        """
        Funcionalidad: Verifica si ya hay una persona con esa cedula.
        Entrada: Cedula a buscar.
        Salida: True si ya existe, False si no.
        """
        for persona in self.listaPersonas:
            if persona.obtenerCedula() == pCedula:
                return True
        return False

    def validarCita(self):
        """
        Funcionalidad: Revisa el formato de la cita y que no este repetida.
        Entrada: Ninguna
        Salida: Descripcion del error, "" si es valida.
        """
        cedula = self.obtenerCedula()
        if not validarCedula(cedula):
            return ("La cita debe tener el formato P-TTTT-AAAA, con "
                    "numeros, y la provincia del 1 al 7.")
        if self.existeCedula(cedula):
            return "Ya existe una persona registrada con esa cita."
        return ""

    def validarDatos(self):
        """
        Funcionalidad: Revisa nombre, apellidos y ubicacion, y que la
        provincia corresponda al primer digito de la cita.
        Entrada: Ninguna
        Salida: Descripcion del error, "" si son validos.
        """
        if self.cajaNombre.get().strip() == "":
            return "Debe digitar el nombre."
        if self.cajaApellidos.get().strip() == "":
            return "Debe digitar los apellidos."
        if (self.comboProvincia.get() == "" or self.comboCanton.get() == ""
                or self.comboDistrito.get() == ""):
            return "Debe seleccionar provincia, cantón y distrito."
        if (self.idsProvincias[self.comboProvincia.get()]
                != self.obtenerCedula()[0]):
            return ("La provincia no corresponde al primer dígito de la "
                    "cita (1 San José, 2 Alajuela, 3 Cartago, 4 Heredia, "
                    "5 Guanacaste, 6 Puntarenas, 7 Limón).")
        return ""

    def validarNacimiento(self):
        """
        Funcionalidad: Revisa que la fecha de nacimiento exista.
        Entrada: Ninguna
        Salida: (str): Descripcion del error, "" si es valida.
        """
        if not validarFecha(int(self.comboDia.get()),
                            int(self.comboMes.get()),
                            int(self.comboAnio.get())):
            return "La fecha de nacimiento no existe en el calendario."
        return ""

    def validarFormulario(self):
        """
        Funcionalidad: Revisa los datos y se detiene en el primer error.
        Entrada: Ninguna
        Salida: mensaje(str): Descripcion del error, "" si todo es valido.
        """
        mensaje = self.validarCita()
        if mensaje == "":
            mensaje = self.validarDatos()
        if mensaje == "":
            mensaje = self.validarNacimiento()
        return mensaje

    def crearPersona(self):
        """
        Funcionalidad: Crea el objeto Persona con los datos del formulario.
        Entrada: Ninguna
        Salida: (Persona): Persona lista para agregar a la lista.
        """
        padre = self.padres[self.comboPadre.current()]
        madre = self.madres[self.comboMadre.current()]
        nombreCompleto = (self.cajaNombre.get().strip() + " "
                          + self.cajaApellidos.get().strip())
        ubicacion = (self.comboDistrito.get() + " " + self.comboCanton.get()
                     + " " + self.comboProvincia.get())
        fecha = (self.comboDia.get().zfill(2) + "/"
                 + self.comboMes.get().zfill(2) + "/"
                 + self.comboAnio.get())
        return Persona(self.obtenerCedula(), nombreCompleto,
                       self.variableSexo.get(), ubicacion, fecha,
                       padre.obtenerNombreCompleto(),
                       self.comboNacionalidadPadre.get(),
                       madre.obtenerNombreCompleto(),
                       self.comboNacionalidadMadre.get())

    def registrar(self):
        """
        Funcionalidad: Valida, crea la persona, la agrega a la lista,
        actualiza el archivo binario y el total de la ventana principal.
        Entrada: Ninguna
        Salida: Ninguna
        """
        mensaje = self.validarFormulario()
        if mensaje != "":
            messagebox.showerror("Datos inválidos", mensaje,
                                 parent=self.ventana)
            return
        self.listaPersonas.append(self.crearPersona())
        guardarPersonas(self.listaPersonas)
        self.actualizarTotal()
        messagebox.showinfo("Registro exitoso",
                            "La persona fue registrada correctamente.",
                            parent=self.ventana)
        self.limpiar()

    def limpiar(self):
        """
        Funcionalidad: Deja el formulario en su estado inicial.
        Entrada: Ninguna
        Salida: Ninguna
        """
        for caja in (self.cajaProvinciaCita, self.cajaTomo,
                     self.cajaAsiento, self.cajaNombre, self.cajaApellidos):
            caja.delete(0, tk.END)
        self.variableSexo.set(sexoMasculino)
        self.comboProvincia.set("")
        self.reiniciarCombo(self.comboCanton)
        self.reiniciarCombo(self.comboDistrito)
        self.reiniciarFecha()
        self.cargarPadres()
        self.comboNacionalidadPadre.current(0)
        self.comboNacionalidadMadre.current(0)
        self.cajaProvinciaCita.focus()

    def regresar(self):
        """
        Funcionalidad: Cierra esta ventana y muestra la principal.
        Entrada: Ninguna
        Salida: Ninguna
        """
        self.ventana.destroy()
        self.raizPrincipal.deiconify()