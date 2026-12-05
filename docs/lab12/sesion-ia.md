# Sesión de desarrollo asistido por IA — HU-12

## T1 — Pruebas en rojo

- Herramienta utilizada para la propuesta: ChatGPT.
- Solicitud del usuario: «ya está pibe», en respuesta a la indicación de continuar con E3-T1 después de cerrar E1 y E2.
- Contexto de la tarea: la guía del Lab 12, AGENTS.md, los tres documentos de HU-12, el módulo actual de multas y las pruebas de regresión.
- Propuesta de la IA: crear 12 casos de aceptación, mantener `multas.py` y las pruebas anteriores intactas, y preparar un prompt reutilizable para las siguientes tareas. Usar `MODULO` para repetir las mismas pruebas contra el borrador del E5.
- Verificación realizada en una copia del repositorio por ChatGPT: 7 pruebas de aceptación pasan y 5 fallan con `TypeError` porque todavía no existe el argumento `feriados`; en la suite completa, 100 pasan y 5 fallan. La cobertura de líneas de `reservas.multas` fue 100 %. No se pudieron evaluar Ruff, Bandit ni Radon en ese entorno por falta de ejecutables. Esta ejecución no sustituye la evidencia del equipo.

### Revisión de la propuesta

**Prompt de revisión proporcionado:**

> Lee AGENTS.md y los archivos spec.md, plan.md y tasks.md de specs/hu-12/. Revisa únicamente la tarea T1 y las pruebas propuestas en tests/test_hu12_multas.py. Comprueba que cubran los criterios de aceptación y ejecuta las pruebas y compuertas de calidad. No modifiques multas.py ni las pruebas existentes. Los fallos relacionados con el parámetro feriados son esperados durante esta etapa. Resume los resultados y explica por qué las pruebas fallan.

**Resumen de la respuesta de revisión compartida por el equipo:** las pruebas cubren los días cobrables, domingos, feriados, fechas repetidas, devoluciones sin atraso, tarifa negativa, compatibilidad, calendario vacío, cambio de mes y devolución en feriado. No se modificó `multas.py` ni las pruebas existentes. Los cinco fallos se deben a que la función aún no acepta el argumento `feriados`.

**Resultados comunicados:**

| Indicador | Resultado |
|---|---|
| Suite completa | 100 aprobadas, 5 fallidas |
| Cobertura de `reservas.multas` | 100 % |
| Compuertas | 3/7 aprobadas |
| Pruebas | Falla esperada en la fase roja |
| Ruff, Bandit y Radon | No evaluados por falta de disponibilidad en PATH |

La falta de evaluación de las herramientas no demuestra defectos de estilo, seguridad ni complejidad. Se recomienda repetir las compuertas con el PATH configurado y conservar el resultado real en la evidencia de T1.

**Decisión del equipo (propuesta para ratificar): aceptada.** Se acepta la propuesta de pruebas porque cubre los escenarios de la especificación y permite identificar claramente la funcionalidad que falta. Las pruebas anteriores mantienen su comportamiento y los cinco fallos corresponden a la ausencia del calendario de feriados. Se conservarán las pruebas sin cambios para T2, donde se ampliará la función existente hasta conseguir que toda la suite pase. No se considera validada la totalidad de las compuertas hasta ejecutar las herramientas pendientes.

- Evidencia de ejecución: `docs/lab12/compuertas/e3-t1-rojo.json`.
- Asistente en modo agente: nombre pendiente de confirmar por el equipo; se recibió el resultado de la revisión, pero no se indicó la herramienta utilizada.

## T2 a T4

Pendientes. Agregar por tarea el prompt realmente utilizado, resumen de respuesta, decisión del equipo y motivo, resultados de pruebas y compuertas y archivos afectados.
