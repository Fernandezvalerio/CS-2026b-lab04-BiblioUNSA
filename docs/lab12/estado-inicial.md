# E1 — Estado inicial de las compuertas

Se evaluó `reservas.multas`, módulo existente que calcula la multa con exclusión de domingos. No se modificó su implementación ni las pruebas de los laboratorios anteriores. La historia del Lab 12 incorporará el tratamiento de feriados después de especificar los criterios en E2.

## Ejecución del equipo

Entorno: Windows, PowerShell y Python 3.15. Se instalaron las herramientas con `python -m pip install -r requirements-lab12.txt`.

Comandos ejecutados desde la raíz del repositorio:

```powershell
python -m pytest -q tests/
python calidad/verificar.py reservas.multas --salida docs/lab12/compuertas/e1-inicial.json
```

La primera ejecución obtuvo 4/7 compuertas: Ruff, Bandit y Radon no pudieron evaluarse porque sus ejecutables no estaban en PATH. Se corrigió el entorno sin modificar el código fuente y se repitió el verificador.

## Resultado definitivo

| Compuerta | Resultado | Estado |
|---|---|---|
| Dependencias aprobadas | 2 importaciones aprobadas | PASA |
| Pruebas | 93 aprobadas (0,34 s dentro del verificador) | PASA |
| Cobertura | 87,50 % (mínimo 85 %) | PASA |
| Ruff | 0 hallazgos | PASA |
| Bandit | Sin hallazgos | PASA |
| Radon | Máximo A (CC=4) | PASA |
| Secretos | 0 posibles secretos | PASA |

Resultado: **7/7 compuertas aprobadas**. La ejecución independiente de pytest obtuvo 93 pruebas aprobadas en 0,84 s. No quedaron compuertas fallidas en el módulo evaluado. La cobertura de 87,50 % deja margen para incorporar casos adicionales en E3.

Evidencia generada por el verificador: `docs/lab12/compuertas/e1-inicial.json`. Estos resultados corresponden a la ejecución local del equipo; la ejecución de GitHub Actions se comprobará en el Pull Request.

El workflow nuevo ejecuta las pruebas de regresión de `tests/` y las siete compuertas sobre `reservas.multas`. Se conservan los workflows y contratos de arquitectura anteriores. Las dependencias de MCP se mantienen en `requirements-lab11.txt`, fuera del alcance del verificador del Lab 12.
