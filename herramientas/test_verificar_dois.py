"""Pruebas sin red para verificar_dois.py: python3 -m unittest discover herramientas"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from verificar_dois import extraer_registro, normalizar_doi


class TestNormalizarDoi(unittest.TestCase):
    def test_crudo(self):
        self.assertEqual(normalizar_doi("10.1016/j.agsy.2023.103783"), "10.1016/j.agsy.2023.103783")

    def test_prefijos(self):
        self.assertEqual(normalizar_doi("doi:10.1000/xyz"), "10.1000/xyz")
        self.assertEqual(normalizar_doi("https://doi.org/10.1000/xyz"), "10.1000/xyz")
        self.assertEqual(normalizar_doi("  10.1000/xyz  "), "10.1000/xyz")


class TestExtraerRegistro(unittest.TestCase):
    def test_registro_completo(self):
        datos = {
            "message": {
                "DOI": "10.1000/xyz",
                "title": ["Un título de prueba"],
                "author": [
                    {"family": "Pérez", "given": "Ana"},
                    {"family": "Gómez", "given": "Luis"},
                ],
                "published": {"date-parts": [[2024, 5, 1]]},
                "container-title": ["Revista de Prueba"],
                "update-to": [],
            }
        }
        registro = extraer_registro(datos)
        self.assertEqual(registro["titulo"], "Un título de prueba")
        self.assertEqual(registro["autores"], ["Pérez, Ana", "Gómez, Luis"])
        self.assertEqual(registro["anio"], 2024)
        self.assertEqual(registro["actualizaciones"], [])

    def test_retractacion(self):
        datos = {
            "message": {
                "DOI": "10.1000/retractado",
                "title": ["Artículo retractado"],
                "update-to": [
                    {"type": "retraction", "DOI": "10.1000/aviso", "updated": {"date-time": "2025-01-01T00:00:00Z"}}
                ],
            }
        }
        registro = extraer_registro(datos)
        self.assertEqual(len(registro["actualizaciones"]), 1)
        self.assertEqual(registro["actualizaciones"][0]["tipo"], "retraction")

    def test_registro_vacio(self):
        registro = extraer_registro({"message": {}})
        self.assertEqual(registro["titulo"], "")
        self.assertIsNone(registro["anio"])


if __name__ == "__main__":
    unittest.main()
