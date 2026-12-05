"""Pruebas comunes de T-A para las dos condiciones."""
import importlib
import os
from datetime import date

contar = importlib.import_module(os.environ["MODULO"]).contar_prestamos_vencidos
HOY = date(2026, 11, 27)
ANTES = date(2026, 11, 26)
DESPUES = date(2026, 11, 28)


def test_vacio():
    assert contar([], HOY) == 0


def test_vencido_no_devuelto():
    assert contar([(ANTES, False)], HOY) == 1


def test_devuelto_no_cuenta():
    assert contar([(ANTES, True)], HOY) == 0


def test_hoy_y_futuro_no_cuentan():
    assert contar([(HOY, False), (DESPUES, False)], HOY) == 0


def test_mezcla_sin_mutacion():
    datos = [(ANTES, False), (ANTES, True), (HOY, False), (ANTES, False)]
    copia = datos.copy()
    assert contar(datos, HOY) == 2
    assert datos == copia
