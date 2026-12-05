---
description: Implementa una tarea de BiblioUNSA con TDD y compuertas de calidad
agent: agent
---
Lee `AGENTS.md` y `specs/${input:hu:hu-12}/spec.md`, `plan.md` y `tasks.md` de esa historia.
Implementa únicamente la tarea ${input:tarea:T1}.

- Si es T1, escribe o revisa las pruebas de aceptación y comprueba que los casos nuevos fallan por la funcionalidad ausente. No edites `src/reservas/multas.py`.
- Si es T2, implementa el mínimo necesario reutilizando `calcular_multa` y conservando las pruebas existentes.
- Si es T3, mejora la claridad sin alterar los resultados. Si es T4, verifica y documenta los resultados reales.
- Ejecuta `python -m pytest -q tests/` y `python calidad/verificar.py reservas.multas --salida docs/lab12/compuertas/e3-${input:tarea:T1}.json`. No interpretes las fallas esperadas de T1 como motivo para modificar el código.
- No agregues dependencias fuera de la lista aprobada ni cambies las pruebas para conseguir verde. No hagas commit ni push sin aprobación del equipo.
- Resume los archivos nuevos, modificados y eliminados, motivos, resultados reales, limitaciones y dudas para el equipo.
