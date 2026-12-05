# ADR-012: Política de uso de IA en el desarrollo

- Estado: Propuesto (pendiente de ratificación del equipo).
- Fecha: 2026-12-05.
- Decisores: integrantes del equipo BiblioUNSA.

## Contexto

BiblioUNSA es un monolito modular en Python (ADR-001), con controles de arquitectura del Lab 08 y componentes agénticos y MCP de los Labs 10 y 11. El Lab 12 incorporó asistencia de IA al desarrollo de la HU-12, cálculo de multas excluyendo domingos y feriados. La experiencia mostró que la IA puede agilizar tareas, pero también introducir errores que no se descubren mediante una revisión superficial. El borrador del E5 aprobó siete de ocho compuertas y falló dos pruebas de fechas límite, pese a lograr cobertura del 100 %.

## Alternativas consideradas

1. Desarrollo sin asistencia de IA: mantiene el control directo del código, pero renuncia a la ayuda en tareas repetitivas y de exploración.
2. Uso de IA sin especificaciones ni revisión: permite avanzar rápidamente, pero aumenta el riesgo de aceptar defectos, dependencias inadecuadas o cambios fuera del alcance.
3. Desarrollo asistido guiado por especificación, TDD, compuertas y revisión humana: combina la ayuda de la IA con resultados verificables y responsabilidad del equipo.

## Decisión

Adoptaremos la tercera alternativa. GitHub Copilot en modo agente y ChatGPT son las herramientas permitidas inicialmente; otras requieren evaluación y aprobación del equipo. El asistente debe leer `AGENTS.md` y la especificación aplicable. Se trabajará una tarea a la vez, con pruebas antes del código, implementación mínima y refactorización respaldada por pruebas.

### Alcance de la delegación

- Se permite solicitar borradores de especificaciones, casos de prueba, implementaciones acotadas, refactorizaciones, documentación y sugerencias de revisión.
- La aceptación de requisitos, cambios de arquitectura, reglas de negocio, permisos, dependencias y decisiones de integración corresponde a personas del equipo. El asistente no puede aprobar su propio código, fusionar PR de forma autónoma ni realizar operaciones con datos institucionales reales.
- Se conservan las restricciones de los ADR-010 y ADR-011: toda escritura MCP que requiera autorización debe recibir aprobación humana en el host.

### Compuertas y revisión

Para la HU-12, `python calidad/verificar.py reservas.multas` ejecuta ocho compuertas: dependencias aprobadas, pruebas, cobertura de líneas >= 85 %, cobertura de ramas >= 85 %, Ruff, Bandit, Radon (máximo B) y detección de posibles secretos. Además, se ejecutará `python -m pytest -q tests/` y se conservarán los controles de arquitectura y de CI anteriores. Las herramientas ausentes, resultados inválidos o compuertas fallidas no equivalen a aprobación.

Cada cambio se desarrolla en una rama y se integra por Pull Request con CI en verde y revisión de otro integrante según `calidad/revision_pr.md`. El equipo debe comprender el código, comprobar sus contratos y conservar las pruebas anteriores. Las observaciones de IA se contrastan con evidencia: por ejemplo, en E4 se verificó mediante Git que el commit de T4 y su evidencia sí estaban en el historial integrado.

### Trazabilidad

Cada tarea tendrá un commit verificable. Cuando se use IA, se indicará el asistente real mediante una nota `Asistencia-IA: GitHub Copilot`, `Asistencia-IA: ChatGPT` o una descripción equivalente en el PR. Se conservarán los prompts, decisiones y evidencias relevantes en `docs/lab12/`. No se inventarán tiempos, revisiones, aprobaciones ni resultados. La aprobación humana debe preceder a la integración del cambio revisado.

### Datos, dependencias y licencias

- Usar datos ficticios; no enviar DNI, credenciales, tokens, datos personales reales ni información institucional reservada a asistentes. No almacenar secretos en código, pruebas, prompts o historial.
- Verificar la existencia, procedencia, licencia y necesidad de cada dependencia antes de incorporarla a `calidad/dependencias_aprobadas.txt`. No instalar paquetes sugeridos sin revisión.
- Respetar las licencias de código y documentación externos, conservar atribuciones exigidas y rechazar fragmentos de procedencia o licencia incompatible. No compartir código ajeno sin autorización.
- No usar `shell=True`, `eval`, `exec`, deserialización insegura ni SQL o rutas construidos sin validación con entradas externas. No desactivar pruebas ni compuertas para lograr una aprobación.

## Consecuencias

- Positivas: mayor trazabilidad, posibilidad de detectar defectos antes de integrar y apoyo en tareas pequeñas. En E6, los tiempos promedio reportados fueron 0.455 min con IA y 2.30 min sin IA (reducción observada del 80.22 %).
- Negativas / riesgos: tiempo adicional de revisión, posibles falsos positivos, dependencia excesiva del asistente y defectos no cubiertos por las pruebas. La muestra de E6 es pequeña y no permite generalizar a todo el proyecto; quedan pendientes los datos de revisión cruzada que no se han confirmado.
- Mitigación: mantener especificaciones, pruebas de regresión, compuertas, revisión humana y registro de decisiones. Revisar esta política cuando cambien las herramientas o los riesgos del proyecto.
