"""Pruebas de aceptación de HU-12; fechas y tarifas ficticias."""
import importlib
import os
from datetime import date
from decimal import Decimal

import pytest

# Permite usar exactamente las mismas pruebas con el borrador del E5.
calcular_multa = importlib.import_module(
    os.environ.get("MODULO", "reservas.multas")
).calcular_multa
TARIFA = Decimal("2.00")
VENCIMIENTO = date(2026, 11, 14)


def test_atraso_en_dias_cobrables():
    assert calcular_multa(date(2026, 11, 9), date(2026, 11, 12), TARIFA) == Decimal("6.00")


def test_excluye_domingos_y_feriados():
    assert calcular_multa(
        VENCIMIENTO, date(2026, 11, 17), TARIFA, feriados=[date(2026, 11, 16)]
    ) == Decimal("2.00")


def test_feriado_en_domingo_y_repetido():
    assert calcular_multa(
        VENCIMIENTO, date(2026, 11, 16), TARIFA, feriados=[date(2026, 11, 15)] * 2
    ) == Decimal("2.00")


@pytest.mark.parametrize("devolucion", [date(2026, 11, 13), VENCIMIENTO])
def test_devolucion_sin_atraso(devolucion):
    assert calcular_multa(VENCIMIENTO, devolucion, TARIFA) == Decimal("0.00")


@pytest.mark.parametrize("devolucion", [date(2026, 11, 13), VENCIMIENTO, date(2026, 11, 16)])
def test_tarifa_negativa(devolucion):
    with pytest.raises(ValueError, match="negativa"):
        calcular_multa(VENCIMIENTO, devolucion, Decimal("-2.00"))


def test_compatibilidad_sin_calendario():
    assert calcular_multa(VENCIMIENTO, date(2026, 11, 16), TARIFA) == Decimal("2.00")


def test_calendario_vacio_explicito():
    assert calcular_multa(VENCIMIENTO, date(2026, 11, 16), TARIFA, feriados=()) == Decimal("2.00")


def test_cambio_de_mes_y_feriados_fuera_del_intervalo():
    feriados = {date(2026, 11, 30), date(2026, 12, 1), date(2026, 12, 3)}
    assert calcular_multa(
        date(2026, 11, 30), date(2026, 12, 2), TARIFA, feriados=feriados
    ) == Decimal("2.00")


def test_devolucion_en_feriado():
    assert calcular_multa(
        date(2026, 11, 16), date(2026, 11, 17), TARIFA, feriados=[date(2026, 11, 17)]
    ) == Decimal("0.00")
