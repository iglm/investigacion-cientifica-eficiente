#!/usr/bin/env python3
"""Verifica DOI contra la API pública de Crossref.

Para cada DOI reporta si existe y, si existe, título, autores, año y
actualizaciones registradas (retractaciones y correcciones). Solo usa la
biblioteca estándar de Python.

Uso:
    python3 verificar_dois.py 10.1016/j.agsy.2023.103783
    python3 verificar_dois.py --archivo dois.txt

Pase los DOI en crudo, sin codificar: la herramienta codifica por su cuenta.
Código de salida: 0 si todos resuelven sin actualizaciones; 1 si alguno no
resuelve o trae actualizaciones registradas; 2 en error de uso.
"""

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

CROSSREF_API = "https://api.crossref.org/works/"


def normalizar_doi(texto):
    """Quita prefijos comunes y espacios; devuelve el DOI en crudo."""
    doi = texto.strip()
    for prefijo in ("https://doi.org/", "http://doi.org/", "doi:"):
        if doi.lower().startswith(prefijo):
            doi = doi[len(prefijo):]
            break
    return doi.strip()


def extraer_registro(datos):
    """Extrae los campos de interés del JSON de Crossref (función pura)."""
    mensaje = datos.get("message", {})
    titulos = mensaje.get("title") or []
    autores = []
    for autor in mensaje.get("author") or []:
        apellido = autor.get("family", "").strip()
        nombre = autor.get("given", "").strip()
        if apellido and nombre:
            autores.append(f"{apellido}, {nombre}")
        elif apellido:
            autores.append(apellido)
        elif autor.get("name"):
            autores.append(autor["name"])
    anio = None
    for campo in ("published", "published-print", "published-online", "issued"):
        partes = (mensaje.get(campo) or {}).get("date-parts") or []
        if partes and partes[0] and partes[0][0]:
            anio = partes[0][0]
            break
    actualizaciones = []
    for actualizacion in mensaje.get("update-to") or []:
        actualizaciones.append(
            {
                "tipo": actualizacion.get("type", ""),
                "doi": actualizacion.get("DOI", ""),
                "fecha": actualizacion.get("updated", {}).get("date-time", ""),
            }
        )
    return {
        "doi": mensaje.get("DOI", ""),
        "titulo": titulos[0] if titulos else "",
        "autores": autores,
        "anio": anio,
        "revista": (mensaje.get("container-title") or [""])[0],
        "actualizaciones": actualizaciones,
    }


def consultar_crossref(doi, timeout=20):
    """Consulta Crossref; devuelve (estado, registro_o_mensaje)."""
    url = CROSSREF_API + urllib.parse.quote(doi, safe="")
    peticion = urllib.request.Request(
        url, headers={"Accept": "application/json", "User-Agent": "verificar-dois/1.0"}
    )
    try:
        with urllib.request.urlopen(peticion, timeout=timeout) as respuesta:
            datos = json.loads(respuesta.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return "no_resuelve", "Crossref no conoce este DOI (404)"
        return "error", f"Crossref respondió HTTP {error.code}"
    except (urllib.error.URLError, TimeoutError, ValueError) as error:
        return "error", f"No se pudo consultar Crossref: {error}"
    return "ok", extraer_registro(datos)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("dois", nargs="*", help="DOI en crudo, sin codificar")
    parser.add_argument("--archivo", help="Archivo con un DOI por línea")
    args = parser.parse_args(argv)

    lista = list(args.dois)
    if args.archivo:
        with open(args.archivo, encoding="utf-8") as archivo:
            lista.extend(
                linea.strip()
                for linea in archivo
                if linea.strip() and not linea.strip().startswith("#")
            )
    if not lista:
        parser.error("pase al menos un DOI o --archivo")

    problemas = 0
    for texto in lista:
        doi = normalizar_doi(texto)
        estado, resultado = consultar_crossref(doi)
        if estado != "ok":
            problemas += 1
            print(f"[NO RESUELVE] {doi} — {resultado}")
            continue
        print(f"[OK] {resultado['doi']} ({resultado['anio']}) {resultado['titulo']}")
        if resultado["autores"]:
            print(f"     Autores: {'; '.join(resultado['autores'])}")
        if resultado["revista"]:
            print(f"     Revista: {resultado['revista']}")
        for actualizacion in resultado["actualizaciones"]:
            problemas += 1
            print(
                f"     [ACTUALIZACIÓN] tipo={actualizacion['tipo']} "
                f"doi={actualizacion['doi']} fecha={actualizacion['fecha']}"
            )
    print(f"\nTotal: {len(lista)} DOI, problemas: {problemas}")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
