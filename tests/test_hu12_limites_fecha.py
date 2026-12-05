"""Casos adicionales de E5; no sustituyen las pruebas originales de TDD."""
import importlib
import os
from datetime import date, timedelta
from decimal import Decimal

calcular_multa = importlib.import_module(
    os.environ.get("MODULO", "reservas.multas")
).calcular_multa
TARIFA = Decimal("2.00")


def test_sin_atraso_en_fecha_maxima():
    assert calcular_multa(date.max, date.max, TARIFA) == Decimal("0.00")


def test_devolucion_en_fecha_maxima():
    # 9999-12-31 es viernes y es el único día de atraso.
    assert calcular_multa(date.max - timedelta(days=1), date.max, TARIFA) == TARIFA
