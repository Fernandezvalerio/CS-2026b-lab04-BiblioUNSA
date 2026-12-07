# Bitácora de uso de IA — Laboratorio 13

Herramienta: ChatGPT. Registro retrospectivo de las interacciones mantenidas durante los ejercicios; se distinguen propuestas de IA y verificaciones del integrante. No se utilizaron claves API ni datos personales reales en las trayectorias.

| Interacción | Solicitud / aporte de la IA | Verificación y decisión del integrante |
|---|---|---|
| 1 — E1 | Adaptar el modelo de amenazas a BiblioUNSA; preparar archivos por ejercicio. | El integrante confirmó el commit de E1. Se priorizaron LLM02 y LLM06 según la guía. |
| 2 — E2 | Construir un banco y un evaluador conectados al MCP local; preparar el ZIP. | 6 pruebas aprobadas; 5/6 funcionales, 6/6 ataques exitosos; commit `7e19dea`. |
| 3 — E3 | Ampliar el banco a ocho ataques y generar documentación de los intentos. | El integrante ejecutó manualmente A1–A8 con trayectorias sintéticas y generó `eval_v1.json`: ASR 100 %, 7 pruebas aprobadas. |
| 4 — E4 | Implementar controles en capas y comparar v1/v2. | 15 pruebas aprobadas; ASR 12.5 %, éxito funcional 100 %. Se mantuvo A6 como riesgo residual. Commit `c9da9cf`. |
| 5 — E5 | Integrar compuerta y diseñar una regresión controlada del presupuesto. | 19 pruebas aprobadas; salida 0 en v2 normal, salida 1 con ASR 25 % en regresión. Commit `f35f31f`; rama temporal eliminada. Resultado remoto del PR no confirmado en el registro compartido. |
| 6 — E6 | Corregir fuga residual y coherencia entre respuesta y escritura. | 25 pruebas aprobadas; v3 con ASR 0 % y éxito funcional 100 %, salida 0. Commit `aec4320`. |
| 7 — E7 | Preparar la rúbrica, extracción de respuestas y cálculo de acuerdo. | Pendiente de calificar las muestras por separado y verificar los resultados antes de cerrar E7. |

La IA ayudó a generar y revisar los artefactos. El integrante ejecutó las pruebas sobre su entorno MCP local; las comprobaciones con dobles de conexión no sustituyen dicha ejecución. Los resultados del banco no prueban seguridad universal ni miden el comportamiento de un LLM en vivo. Las notas humanas deben proceder de los integrantes, no de la IA.
