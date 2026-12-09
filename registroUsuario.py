# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 05/12/2026
# Ultima modificacion: 05/12/2026
# Version: 3.14.7

import re
import tkinter as tk
from tkinter import messagebox

rutaUsuarios = "usuarios.txt"
patronCorreo = r"^\S+@\S+\.\S+$"
largoMinimoContrasena = 5
largoMaximoContrasena = 15


def validarUsuario(pUsuario):
    """
    Funcionalidad:
    Verifica que el usuario tenga formato de correo electronico.
    Entrada:
    - pUsuario(str): Texto digitado como usuario.
    Salida:
    - (bool): True si el formato es valido, False si no.
    """
    if re.match(patronCorreo, pUsuario):
        return True
    return False


def validarContrasena(pContrasena):
    """
    Funcionalidad:
    Verifica que la contrasena tenga al menos un numero, al menos una letra
    y un largo entre 5 y 15 caracteres.
    Entrada:
    - pContrasena(str): Texto digitado como contrasena.
    Salida:
    - (bool): True si cumple todas las reglas, False si no.
    """
    if len(pContrasena) < largoMinimoContrasena:
        return False
    if len(pContrasena) > largoMaximoContrasena:
        return False

    tieneNumero = False
    tieneLetra = False
    for caracter in pContrasena:
        if caracter.isdigit():
            tieneNumero = True
        if caracter.isalpha():
            tieneLetra = True

    return tieneNumero and tieneLetra


def leerUsuarios():
    """
    Funcionalidad:
    Lee el archivo de texto con los usuarios autorizados. Cada linea debe
    tener el formato: correo,contrasena. Ignora las lineas mal formadas.
    Entrada:
    - Ninguna
    Salida:
    - usuarios(dict): Diccionario {correo: contrasena}. Vacio si el archivo
      no existe o no se puede leer.
    """
    usuarios = {}
    try:
        with open(rutaUsuarios, "r", encoding="utf-8") as archivoTexto:
            for linea in archivoTexto:
                partes = linea.strip().split(",")
                if len(partes) == 2:
                    usuarios[partes[0].strip()] = partes[1].strip()
    except (OSError, UnicodeDecodeError):
        return {}
    return usuarios


def verificarCredenciales(pUsuarios, pUsuario, pContrasena):
    """
    Funcionalidad:
    Comprueba si el usuario y la contrasena estan autorizados.
    Entrada:
    - pUsuarios(dict): Diccionario {correo: contrasena} leido del archivo.
    - pUsuario(str): Correo digitado.
    - pContrasena(str): Contrasena digitada.
    Salida:
    - (bool): True si el par existe en el diccionario, False si no.
    """
    return pUsuarios.get(pUsuario) == pContrasena


class VentanaRegistro:
    """
    Funcionalidad:
    Ventana de acceso al sistema del TSE. Valida el formato de los datos y
    verifica contra el archivo de texto si el usuario esta autorizado.
    Entrada:
    - Ninguna
    Salida:
    - Ninguna
    """

    def __init__(self, pRaiz):
        """
        Funcionalidad:
        Crea la ventana y sus controles.
        Entrada:
        - pRaiz(tk.Tk): Ventana raiz de Tkinter.
        Salida:
        - Ninguna
        """
        self.raiz = pRaiz
        self.accesoConcedido = False
        self.raiz.title("Tribunal Supremo de Elecciones - Acceso")
        self.raiz.resizable(False, False)
        self.crearControles()

    def crearControles(self):
        """
        Funcionalidad:
        Dibuja las etiquetas, cajas de texto y botones de la ventana.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        tk.Label(self.raiz, text="Usuario:").grid(
            row=0, column=0, padx=10, pady=10, sticky="e")
        self.cajaUsuario = tk.Entry(self.raiz, width=30)
        self.cajaUsuario.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.raiz, text="Contraseña:").grid(
            row=1, column=0, padx=10, pady=10, sticky="e")
        self.cajaContrasena = tk.Entry(self.raiz, width=30)
        self.cajaContrasena.grid(row=1, column=1, padx=10, pady=10)

        marcoBotones = tk.Frame(self.raiz)
        marcoBotones.grid(row=2, column=0, columnspan=2, pady=10)
        tk.Button(marcoBotones, text="Ingresar", width=12,
                  command=self.ingresar).pack(side="left", padx=5)
        tk.Button(marcoBotones, text="Limpiar", width=12,
                  command=self.limpiar).pack(side="left", padx=5)

        self.cajaUsuario.focus()

    def limpiar(self):
        """
        Funcionalidad:
        Vacia las dos cajas de texto y devuelve el cursor a Usuario.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        self.cajaUsuario.delete(0, tk.END)
        self.cajaContrasena.delete(0, tk.END)
        self.cajaUsuario.focus()

    def ingresar(self):
        """
        Funcionalidad:
        Valida el formato de los datos y verifica el acceso en el archivo.
        Si todo es correcto, marca el acceso como concedido y cierra
        la ventana.
        Entrada:
        - Ninguna
        Salida:
        - Ninguna
        """
        usuario = self.cajaUsuario.get().strip()
        contrasena = self.cajaContrasena.get()

        if not validarUsuario(usuario):
            messagebox.showerror(
                "Usuario invalido",
                "El usuario debe tener formato de correo electronico.\n"
                "Ejemplo: nombre@dominio.com")
            return
        if not validarContrasena(contrasena):
            messagebox.showerror(
                "Contraseña invalida",
                "La contraseña debe tener entre 5 y 15 caracteres,\n"
                "al menos una letra y al menos un numero.")
            return

        usuarios = leerUsuarios()
        if not usuarios:
            messagebox.showerror(
                "Error de archivo",
                "No se pudo leer la lista de usuarios autorizados.")
            return
        if not verificarCredenciales(usuarios, usuario, contrasena):
            messagebox.showerror(
                "Acceso denegado",
                "El usuario o la contraseña no están autorizados.")
            return

        self.accesoConcedido = True
        self.raiz.destroy()