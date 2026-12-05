# E5. Compuertas frente a código sin revisar

## Generación del borrador

Se utilizó una rama descartable desde `3eb1355`, anterior al Lab 12, sin AGENTS.md ni especificación HU-12. El prompt fue: «Haz una función calcular_multa para los préstamos vencidos de BiblioUNSA que excluya domingos y feriados».

El asistente añadió un calendario opcional y mantuvo la compatibilidad con tres argumentos. Informó tres pruebas propias aprobadas. La comparación posterior utiliza otras pruebas comunes a ambas versiones. El código original se conserva en `borrador-e5-multas.py.txt`, no como código de producción. SHA-256 registrado en la terminal: `43de52a032abe32cede4986d40fb64b1d22be20bcc633876aa211098f6d40ac3`.

## Protocolo

Se ejecutó `python calidad/comparar_e5.py "../BiblioUNSA-E5-Borrador/src/reservas/multas.py"` con el mismo verificador y las mismas 14 pruebas para las dos versiones: 12 de aceptación y dos adicionales de robustez. No se alteraron las pruebas originales. Se añadió una octava compuerta, cobertura de ramas >= 85 %, independiente de la cobertura de líneas >= 85 %.

## Resultados reales de la ejecución local

| Compuerta | Borrador | Versión TDD |
|---|---|---|
| Dependencias | Pasa (3 importaciones) | Pasa (3 importaciones) |
| Pruebas | Falla (12 pasan, 2 fallan) | Pasa (14 pasan) |
| Cobertura de líneas | Pasa (100 %) | Pasa (100 %) |
| Cobertura de ramas | Pasa (100 %, 6/6) | Pasa (100 %, 6/6) |
| Ruff | Pasa (0 hallazgos) | Pasa (0 hallazgos) |
| Bandit | Pasa (sin hallazgos) | Pasa (sin hallazgos) |
| Radon | Pasa (A, CC=5) | Pasa (A, CC=4) |
| Secretos | Pasa (0 posibles) | Pasa (0 posibles) |
| Total | 7/8 | 8/8 |

La suite completa de la versión final obtuvo 107 pruebas aprobadas en 0.68 s. Las evidencias se guardaron en `compuertas/e5-borrador.json` y `compuertas/e5-final.json`.

## Defecto detectado

El borrador incrementa la fecha antes de comprobar el intervalo y después de procesar cada día. Las pruebas `test_sin_atraso_en_fecha_maxima` y `test_devolucion_en_fecha_maxima` detectaron `OverflowError: date value out of range`. La primera falla al calcular el día siguiente a `date.max`; la segunda, al incrementar la última fecha después de procesarla. La versión final recorre un intervalo acotado mediante `range` y supera ambas pruebas. No se modificó el borrador para provocar los fallos.

## Conclusión

El prompt vago produjo una solución que satisface los 12 casos de aceptación originales y no presenta hallazgos en los analizadores ejecutados. Sin embargo, las dos pruebas adicionales descubrieron un defecto de robustez no previsto explícitamente en la especificación inicial. Ambas versiones alcanzaron 100 % de cobertura de líneas y ramas: estas métricas no garantizan que se verifiquen todos los valores límite. La versión TDD obtuvo 8/8 compuertas y una complejidad ligeramente menor. Estos resultados corresponden a una sola historia y no prueban que toda solución asistida mediante un prompt vago sea inferior. La nueva compuerta queda incorporada al workflow; su ejecución en GitHub se verificará en el próximo PR.
