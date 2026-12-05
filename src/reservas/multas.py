"""Cálculo de multa por retraso (regla de laboratorio)."""
from collections.abc import Collection
from datetime import date, timedelta
from decimal import Decimal


def calcular_multa(
    vencimiento: date,
    devolucion: date,
    tarifa: Decimal,
    *,
    feriados: Collection[date] = (),
) -> Decimal:
    if tarifa < 0:
        raise ValueError("La tarifa no puede ser negativa")
    dias = max(0, (devolucion - vencimiento).days)
    dias_cobrables = 0
    calendario = set(feriados)
    for dia in range(1, dias + 1):
        fecha = vencimiento + timedelta(days=dia)
        if fecha.weekday() != 6 and fecha not in calendario:
            dias_cobrables += 1
    return tarifa * dias_cobrables
