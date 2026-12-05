# Plan técnico — HU-12

## Base existente

`src/reservas/multas.py` contiene `calcular_multa(vencimiento, devolucion, tarifa)`, que ya excluye domingos, devuelve cero si no hay atraso y rechaza tarifas negativas. `tests/test_issue_01.py` protege el comportamiento de domingos y devoluciones a tiempo. E1 registró 93 pruebas aprobadas, 87,50 % de cobertura del módulo y 7/7 compuertas aprobadas.

## Diseño propuesto

- Mantener el cálculo en `src/reservas/multas.py`, respetando el monolito modular de ADR-001 y los contratos del Lab 08.
- Ampliar la función existente sin duplicar sus reglas. Contrato propuesto:

```python
from collections.abc import Collection
from datetime import date
from decimal import Decimal


def calcular_multa(
    vencimiento: date,
    devolucion: date,
    tarifa: Decimal,
    *,
    feriados: Collection[date] = (),
) -> Decimal:
    ...
```

- Conservar los tres argumentos posicionales anteriores. El calendario es opcional, de solo lectura y se pasa por nombre. Usar una tupla vacía como valor predeterminado inmutable.
- Validar la tarifa como antes. Recorrer fechas reales con `timedelta`, desde el día siguiente al vencimiento hasta la devolución, y excluir domingos y fechas del calendario usando una sola condición. Convertir el calendario a un conjunto si resulta conveniente para las consultas y los duplicados.
- Si la expresión se vuelve difícil de leer, separar el predicado de día cobrable en una función privada. Mantener complejidad máxima B por función.
- Trabajar únicamente con biblioteca estándar y las herramientas de desarrollo aprobadas. No consultar servicios externos, escribir archivos, cambiar objetos de préstamo ni agregar dependencias nuevas.

## Verificación y archivos previstos para E3

- Nuevo: `tests/test_hu12_multas.py`, con escenarios de la especificación y datos ficticios.
- Modificado: `src/reservas/multas.py`, solo después de demostrar las pruebas en rojo.
- Nuevos: `.github/prompts/implementar-tarea.prompt.md` y `docs/lab12/sesion-ia.md`, para el flujo y la evidencia del asistente en modo agente.
- Mantener intacto `tests/test_issue_01.py`.
- Ejecutar después de cada tarea `python -m pytest -q tests/` y `python calidad/verificar.py reservas.multas`. Guardar salidas reales; T1 debe producir fallos de aceptación esperados. En las tareas de implementación y refactorización se exige estado verde.
- Cobertura de líneas del módulo >= 85 %, Ruff y Bandit sin hallazgos, Radon máximo B, importaciones aprobadas y ausencia de secretos detectados. Conservar los controles previos de CI.
