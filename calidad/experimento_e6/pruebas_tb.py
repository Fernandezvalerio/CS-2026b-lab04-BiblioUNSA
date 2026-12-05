"""Pruebas comunes de T-B para las dos condiciones."""
import importlib
import os

contar = importlib.import_module(os.environ["MODULO"]).contar_ejemplares_disponibles


def test_vacio():
    assert contar([], "Central") == 0


def test_disponible_en_biblioteca():
    assert contar([("Central", True)], "Central") == 1


def test_no_disponible_no_cuenta():
    assert contar([("Central", False)], "Central") == 0


def test_otra_biblioteca_y_mayusculas():
    assert contar([("Ingenieria", True), ("central", True)], "Central") == 0


def test_mezcla_sin_mutacion():
    datos = [("Central", True), ("Central", False), ("Ingenieria", True), ("Central", True)]
    copia = datos.copy()
    assert contar(datos, "Central") == 2
    assert datos == copia
