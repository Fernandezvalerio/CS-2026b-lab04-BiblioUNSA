# HU-12 — Cálculo de multas por préstamos vencidos

Estado: borrador para revisión del equipo (E2).

## Historia de usuario

Como bibliotecario de BiblioUNSA, quiero calcular la multa de un préstamo devuelto fuera de plazo, descontando los domingos y feriados, para cobrar únicamente los días de atraso que correspondan.

## Reglas de negocio

- El día de vencimiento no genera multa; se evalúan los días posteriores hasta la devolución, inclusive.
- Se cobran los días de lunes a sábado que no estén en el calendario de feriados suministrado. Un domingo que también sea feriado se excluye una sola vez.
- La tarifa diaria se recibe como `Decimal`. La multa es la tarifa multiplicada por los días cobrables. Si la devolución es anterior o igual al vencimiento, la multa es cero.
- Una tarifa negativa se rechaza con `ValueError`, como en el código existente, incluso cuando no hay retraso.
- El calendario es una colección opcional de fechas `date`; si no se suministra, se conserva el comportamiento previo (solo se excluyen domingos). Fechas repetidas o fuera del intervalo no alteran el resultado.
- Las fechas y tarifas de los ejemplos son ficticias y no representan una tarifa institucional ni un calendario oficial.

## Criterios de aceptación (Gherkin)

```gherkin
Característica: Calcular la multa de un préstamo vencido

  Antecedentes:
    Dada una tarifa diaria de 2.00 soles

  Escenario: Atraso en días cobrables
    Dado un préstamo que vence el 2026-11-09
    Cuando se devuelve el 2026-11-12 sin feriados
    Entonces la multa es 6.00 soles

  Escenario: Exclusión de domingos y feriados
    Dado un préstamo que vence el 2026-11-14
    Y el 2026-11-16 está registrado como feriado ficticio
    Cuando se devuelve el 2026-11-17
    Entonces no se cobra el domingo 2026-11-15 ni el feriado
    Y la multa es 2.00 soles

  Escenario: Feriado en domingo y feriados repetidos
    Dado un préstamo que vence el 2026-11-14
    Y el calendario contiene dos veces el 2026-11-15
    Cuando se devuelve el 2026-11-16
    Entonces la multa es 2.00 soles

  Esquema del escenario: Devolución sin atraso
    Dado un préstamo que vence el 2026-11-14
    Cuando se devuelve el <fecha>
    Entonces la multa es 0.00 soles
    Ejemplos:
      | fecha      |
      | 2026-11-13 |
      | 2026-11-14 |

  Escenario: Rechazo de tarifa negativa
    Dado un préstamo que vence el 2026-11-14
    Cuando se intenta calcular la multa con una tarifa de -2.00 soles
    Entonces se lanza ValueError con un mensaje sobre la tarifa negativa

  Escenario: Compatibilidad sin calendario de feriados
    Dado un préstamo que vence el 2026-11-14
    Cuando se devuelve el 2026-11-16 sin suministrar calendario
    Entonces la multa es 2.00 soles

  Escenario: Cambio de mes y feriados fuera del intervalo
    Dado un préstamo que vence el 2026-11-30
    Y el calendario contiene 2026-11-30, 2026-12-01 y 2026-12-03
    Cuando se devuelve el 2026-12-02
    Entonces solo se cobra el 2026-12-02
    Y la multa es 2.00 soles

  Escenario: Devolución en un feriado
    Dado un préstamo que vence el 2026-11-16
    Y el 2026-11-17 está registrado como feriado ficticio
    Cuando se devuelve el 2026-11-17
    Entonces la multa es 0.00 soles
```

## Fuera de alcance

- Obtener automáticamente feriados oficiales o consumir servicios externos.
- Establecer tarifas institucionales, cobrar multas o procesar pagos.
- Modificar los estados del préstamo, persistencia, interfaz gráfica, API o herramientas MCP.
- Cambiar las pruebas de regresión existentes o introducir nuevas dependencias de producción.

## Revisión del equipo

Antes de iniciar T1, confirmar que el calendario suministrado por el llamador y las reglas de cobro reflejan el alcance acordado. Registrar la aprobación real en el commit o PR; este borrador no acredita una revisión humana ya realizada.
