# AGENTS.md — BiblioUNSA

## Contexto del proyecto
- Monolito modular en Python (ADR-001, `docs/architecture/adr/001-estilo-arquitectonico.md`).
- Módulos funcionales: autenticación y acceso, catálogo, reservas, préstamos y devoluciones, multas e integración académica.
- El prototipo está en `src/reservas/`; los adaptadores académicos están aislados del dominio. Mantener los contratos FF-01 y FF-02 del Lab 08 (`.importlinter`).
- `agentes/` contiene el sistema agéntico del Lab 10 y `agentes/mcp/` la exposición MCP del Lab 11. Mantener sus interfaces y la aprobación humana para operaciones de escritura (ADR-010 y ADR-011).
- Las pruebas de regresión del núcleo están en `tests/`. La historia del Lab 12 amplía `reservas.multas.calcular_multa`, sin duplicar la regla existente de domingos ni cambiar llamadas previas.

## Forma de trabajo
1. Leer este archivo, la arquitectura aplicable y `specs/<hu>/spec.md`, `plan.md` y `tasks.md` antes de implementar una historia.
2. Una tarea pequeña a la vez: escribir o revisar la prueba, comprobar que falla, implementar lo mínimo y volver a ejecutar las pruebas. No cambiar pruebas existentes para hacerlas pasar.
3. Reutilizar el dominio y los servicios existentes. No introducir cambios fuera del alcance aprobado.
4. Indicar archivos creados, modificados o eliminados, motivo, resultados reales de las pruebas y dudas pendientes. Un commit verificable por tarea, con nota de asistencia de IA real.
5. Trabajar en la rama del Lab 12; integrar mediante PR con revisión de otro integrante y CI en verde.

## Compuertas obligatorias
- `python -m pytest -q tests/`: regresión del núcleo del proyecto.
- `python calidad/verificar.py reservas.multas`: dependencias aprobadas, pruebas, cobertura de líneas del módulo >= 85 %, cobertura de ramas del módulo >= 85 %, Ruff, Bandit, Radon (máximo B) y secretos. Cualquier fallo impide aprobar el cambio.
- Conservar los workflows previos y los contratos de arquitectura; no desactivar verificaciones para aprobar CI.

## Prohibiciones
- No instalar ni importar dependencias nuevas sin verificar su existencia, licencia y aprobación del equipo en `calidad/dependencias_aprobadas.txt`.
- No utilizar `shell=True`, `eval`, `exec` ni deserialización insegura con datos externos en código de aplicación. No construir SQL o rutas sin validar entradas.
- No compartir datos personales reales, credenciales, tokens ni código ajeno sin licencia en prompts, pruebas o commits. Usar datos ficticios.
- No fusionar código que el equipo no pueda explicar ni inventar resultados de pruebas, revisiones o experimentos.
