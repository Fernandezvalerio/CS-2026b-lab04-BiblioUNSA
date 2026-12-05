# E7. Bitácora de interacciones con IA

Proyecto: BiblioUNSA — HU-12, cálculo de multas por préstamos vencidos.

Se registran solicitudes, propuestas, resultados y decisiones observables durante el Lab 12. Los prompts se resumen cuando son extensos. Se identifica GitHub Copilot en E6, donde su uso fue confirmado; no se presupone el nombre del agente de las revisiones anteriores.

| N.º | Etapa / herramienta | Solicitud o prompt | Respuesta de la IA | Verificación y decisión registrada |
|---|---|---|---|---|
| 1 | E3-T1 / ChatGPT y revisión con asistente | Revisar únicamente T1, cubrir la especificación y ejecutar las pruebas sin modificar `multas.py`. | Propuso 12 casos de aceptación. La revisión confirmó cinco fallos por el argumento `feriados` aún inexistente. | Se conservaron las pruebas y se registró la fase roja (100 aprobadas y 5 fallidas). Commit `e31ab3f`. |
| 2 | E3-T2 / ChatGPT y revisión con asistente | Incorporar los feriados conservando compatibilidad, sin nuevas dependencias ni cambios en las pruebas. | Propuso un calendario opcional convertido a conjunto y un recorrido acotado por días de atraso. | Implementación incorporada en `dfb880c`; 105 pruebas aprobadas. En la revisión comunicada, tres herramientas no se evaluaron por PATH. |
| 3 | E3-T3 / ChatGPT y revisión con asistente | Revisar la extracción de `_es_dia_cobrable()` sin alterar el comportamiento. | Separó la comprobación del día cobrable y documentó el contrato de la función. | Se mantuvo el cambio: 105 pruebas aprobadas, 100 % de cobertura y 7/7 compuertas. Commit `5a9219e`. |
| 4 | E3-T4 / ChatGPT y revisión con asistente | Verificar trazabilidad de pruebas, criterios y compuertas sin modificar código. | Confirmó que el hash de las pruebas permaneció igual, y reportó 105 pruebas, cobertura de 100 % y 7/7 compuertas. | Se registró el cierre en `60a7101`, incluida la evidencia final `e3-t4-final.json`. |
| 5 | E4 / asistente de revisión | Revisar el diff, detectar defectos reales y comprobar la trazabilidad y CI, sin editar archivos. | No detectó defectos funcionales, pero señaló que faltaba el commit T4 y pidió verificar la evidencia. | La observación quedó descartada respecto al estado integrado mediante `git log`: `60a7101` existe e incluye la evidencia. El SHA originalmente revisado no consta. PR #6 aprobado y fusionado en `25012c4`. |
| 6 | E5 / asistente de programación | «Haz una función calcular_multa para los préstamos vencidos de BiblioUNSA que excluya domingos y feriados». | Generó una implementación con `while` e incrementos de fecha, calendario opcional y tres pruebas propias aprobadas según su respuesta. | Se conservó el borrador como evidencia, pero no se integró. Las dos pruebas de fecha máxima fallaron con `OverflowError`; 7/8 compuertas frente a 8/8 de la versión TDD. |
| 7 | E6-T-A / GitHub Copilot, integrante 1 | Implementar `contar_prestamos_vencidos(prestamos, hoy)` a partir de las tuplas y las pruebas dadas. | Generó una expresión con `sum` que cuenta los préstamos no devueltos y vencidos. | Una interacción, 0.40 min, 5/5 pruebas y 8/8 compuertas al primer intento. Se reportó comprensión del código. |
| 8 | E6-T-B / GitHub Copilot, integrante 2 | Implementar `contar_ejemplares_disponibles(ejemplares, biblioteca)` con comparación exacta y sin modificar entradas. | Se reportó la implementación de la función solicitada. No se recibió el código ni la respuesta textual del asistente para describir más detalles. | Una interacción, 0.51 min y 8/8 compuertas al primer intento según el integrante, que confirmó comprender la solución. |

## Error de IA detectado en E5

El borrador intentaba calcular el día siguiente a `date.max` (`9999-12-31`) antes de comprobar si existía atraso; también incrementaba la fecha después de procesar el último día. En ambos casos se produjo `OverflowError: date value out of range`.

Las pruebas `test_sin_atraso_en_fecha_maxima` y `test_devolucion_en_fecha_maxima`, de `tests/test_hu12_limites_fecha.py`, detectaron este defecto. La compuerta de pruebas falló (12 aprobadas y 2 fallidas), aunque las coberturas de líneas y ramas fueron 100 %. La implementación TDD obtuvo 14/14 pruebas dirigidas y 8/8 compuertas. No se modificó el borrador para provocar el error.

Evidencias: `compuertas/e5-borrador.json`, `compuertas/e5-final.json`, `borrador-e5-multas.py.txt` y `comparacion-e5.md`. SHA-256 del borrador: `43de52a032abe32cede4986d40fb64b1d22be20bcc633876aa211098f6d40ac3`.

## Reflexión

La IA ayudó a preparar pruebas, implementar y refactorizar, pero sus respuestas no sustituyen las comprobaciones. La revisión del E4 mostró que una observación debe contrastarse con el estado real del repositorio, y el E5 mostró que una alta cobertura no descarta defectos con valores límite. El equipo conserva la versión verificada y utiliza las pruebas, las compuertas y la revisión humana para decidir qué integrar.

Los detalles completos están en `sesion-ia.md`, `revision-pr.md`, `comparacion-e5.md` y `experimento.csv`.
