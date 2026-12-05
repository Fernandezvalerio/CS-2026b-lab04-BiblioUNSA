# Tareas — HU-12

Una tarea a la vez. Revisar `AGENTS.md`, `spec.md` y `plan.md` antes de comenzar. Registrar el prompt, resumen de la propuesta, decisión y motivo en `docs/lab12/sesion-ia.md`. Un commit por tarea, indicando la asistencia de IA efectivamente utilizada.

- [x] **T1 — Pruebas en rojo.** Crear `tests/test_hu12_multas.py` con los escenarios de la especificación, incluidos calendario de feriados, tarifa negativa, compatibilidad y devoluciones sin atraso. Ejecutar la suite y las compuertas. Los casos que requieren el parámetro `feriados` deben fallar mientras el código no lo admita; los casos ya soportados deben pasar. No modificar el módulo todavía. Guardar evidencia y hacer commit.
- [x] **T2 — Implementación mínima en verde.** Ampliar `calcular_multa` con el calendario opcional y calcular los días cobrables mediante fechas reales, preservando la validación de tarifa y el comportamiento previo. No cambiar las pruebas de T1. Ejecutar la suite y las compuertas; deben pasar. Guardar evidencia y hacer commit.
- [x] **T3 — Refactorización y claridad.** Revisar si conviene extraer el predicado de día cobrable a una función privada y mejorar la documentación del contrato público sin alterar resultados. Mantener la regla de exclusión en un único lugar. Ejecutar la suite y las compuertas; deben mantenerse en verde. Registrar los cambios reales y hacer commit.
- [x] **T4 — Verificación final y registro.** Comprobar la correspondencia entre cada escenario y sus pruebas, conservar las salidas finales y completar `docs/lab12/sesion-ia.md` con los prompts, respuestas y decisiones reales. Revisar que los archivos cambiados sean los previstos y que las pruebas anteriores permanezcan intactas. Hacer commit de la evidencia y preparar el PR para E4.

> T2: la revisión comunicada confirmó la implementación funcional; el resultado histórico completo debe consultarse en `docs/lab12/compuertas/e3-t2-verde.json`. T3: se comunicaron 7/7 compuertas aprobadas y 105 pruebas de regresión aprobadas. T4: se comunicaron 12/12 pruebas HU-12, 105/105 de regresión, 14/14 dirigidas, cobertura 100 % y 7/7 compuertas; se verificó la secuencia de commits e31ab3f → dfb880c → 5a9219e y la conservación de las pruebas. La tarea técnica está verificada; queda registrar el commit de cierre y ratificar las decisiones propuestas en la sesión de IA.

## Criterio de finalización

Pruebas escritas antes del código y evidencias rojo/verde; regresión intacta; siete compuertas aprobadas en la versión final; commits trazables y registro de la asistencia real. La revisión humana del PR se realizará en E4.
