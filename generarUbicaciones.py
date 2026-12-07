# Elaborado por: Alexandra De Gracia y Diego Kim
# Fecha de creacion: 06/12/2026
# Ultima modificacion: 06/12/2026
# Version: 1.0

import json
import requests

urlBase = "https://ubicaciones.paginasweb.cr"
rutaRespaldo = "ubicaciones.json"


def consultarServicio(pRuta):
    """
    Funcionalidad:
    Consulta el servicio de ubicaciones usando requests y valida la respuesta.
    Entrada:
    - pRuta: Ruta del recurso, por ejemplo "/provincias.json".
    Salida:
    - datos: Diccionario devuelto por el servicio.
    """
    respuesta = requests.get(urlBase + pRuta, timeout=15)
    respuesta.raise_for_status()
    return respuesta.json()


def generarRespaldo():
    """
    Funcionalidad:
    Consulta provincias, cantones y distritos del servicio real y construye
    el diccionario con la estructura requerida para el respaldo local.
    Entrada:
    - Ninguna
    Salida:
    - respaldo: Diccionario con claves "provincias", "cantones" y "distritos".
    """
    provincias = consultarServicio("/provincias.json")
    cantones = {}
    distritos = {}

    for idProvincia in provincias:
        idProvinciaTexto = str(idProvincia)
        cantonesProvincia = consultarServicio(
            "/provincia/" + idProvinciaTexto + "/cantones.json"
        )
        cantones[idProvinciaTexto] = cantonesProvincia

        for idCanton in cantonesProvincia:
            idCantonTexto = str(idCanton)
            claveDistrito = idProvinciaTexto + "-" + idCantonTexto
            distritosCanton = consultarServicio(
                "/provincia/" + idProvinciaTexto
                + "/canton/" + idCantonTexto + "/distritos.json"
            )
            distritos[claveDistrito] = distritosCanton

    respaldo = {
        "provincias": {str(k): v for k, v in provincias.items()},
        "cantones": cantones,
        "distritos": distritos,
    }
    return respaldo


def guardarRespaldo(pRespaldo):
    """
    Funcionalidad:
    Guarda el diccionario de ubicaciones en el archivo JSON local.
    Entrada:
    - pRespaldo: Diccionario completo de provincias, cantones y distritos.
    Salida:
    - Ninguna
    """
    with open(rutaRespaldo, "w", encoding="utf-8") as archivoJson:
        json.dump(pRespaldo, archivoJson, ensure_ascii=False, indent=2)


def main():
    """
    Funcionalidad:
    Ejecuta la descarga completa de ubicaciones valida la estructura
    y guarda el archivo ubicaciones.json si todas las consultas tienen exito.
    Entrada:
    - Ninguna
    Salida:
    - Ninguna
    """
    respaldo = generarRespaldo()
    guardarRespaldo(respaldo)

    totalProvincias = len(respaldo["provincias"])
    totalCantones = sum(len(v) for v in respaldo["cantones"].values())
    totalDistritos = sum(len(v) for v in respaldo["distritos"].values())

    print("Archivo generado:", rutaRespaldo)
    print("Provincias:", totalProvincias)
    print("Cantones:", totalCantones)
    print("Distritos:", totalDistritos)


if __name__ == "__main__":
    main()
