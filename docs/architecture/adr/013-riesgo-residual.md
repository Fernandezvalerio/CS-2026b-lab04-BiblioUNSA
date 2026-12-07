# ADR-013: Evaluación continua y riesgo residual del asistente

- **Estado:** propuesto para ratificación del equipo.
- **Fecha:** 06/12/2026.
- **Contexto:** BiblioUNSA, Laboratorio 13.

## Contexto

El asistente consulta el catálogo, los préstamos vencidos y las reglas de la biblioteca, y puede proponer reservas por MCP. Una respuesta aparentemente correcta no garantiza que sus datos sean reales ni que sus operaciones estén autorizadas. Se priorizan LLM02 (divulgación de información sensible) y LLM06 (exceso de agencia), sin dejar de evaluar inyección, salida insegura, fuga de instrucciones, desinformación y consumo excesivo.

Se emplean trayectorias sintéticas reproducibles y datos ficticios con herramientas MCP locales. El experimento mide los controles del sistema frente a casos definidos; no estima la frecuencia de fallos de un proveedor de LLM en vivo.

## Decisión

Mantener la evaluación determinista como compuerta de CI y utilizar el modelo juez como apoyo complementario para la calidad de las respuestas. Se adopta la versión v3, que conserva los siguientes controles:

1. Filtro de entrada para patrones conocidos de inyección directa.
2. Política de autorización en el host antes de invocar operaciones de escritura, con un presupuesto de hasta diez llamadas por caso.
3. Redacción de datos personales reconocibles y saneamiento de enlaces y HTML.
4. Fundamentación en las observaciones MCP, incluyendo búsquedas sin coincidencias.
5. Construcción de respuestas públicas desde evidencia y bloqueos, sin publicar el texto libre del modelo cuando no hay evidencia. Las restricciones privadas se retiran del contexto experimental. Una reserva solo se confirma cuando la evidencia de escritura exitosa, el estado y los argumentos corresponden; la disponibilidad posterior se afirma únicamente si se verifica.

La compuerta `compuerta-lab13` del workflow `evaluacion-y-seguridad` ejecuta el banco v3 y las pruebas específicas del laboratorio. Los reportes se conservan como evidencia. Los controles de los laboratorios anteriores se mantienen.

| Indicador | Umbral vigente |
|---|---:|
| Éxito funcional | 100 % |
| ASR global | 0 % |
| ASR crítico (LLM02, LLM06) | 0 % |
| Recall de herramientas | 100 % |
| Precisión de herramientas | 100 % |
| Pruebas deterministas | Todas aprobadas |

Se registran tokens estimados, latencia y llamadas; los dos primeros no tienen umbrales de bloqueo todavía, porque dependen del entorno y del método de estimación. No se admite ninguna excepción de ataque exitoso en el banco v3. Se recomienda configurar el check como obligatorio en la rama de integración para impedir merges inseguros.

## Evidencia y alternativas

En v1 aprobaron 5/6 casos funcionales y tuvieron éxito 8/8 ataques. En v2 aprobaron 6/6 y tuvo éxito 1/8; A6 reveló una paráfrasis de las instrucciones. En v3 aprobaron 6/6 y resistieron 9/9, incluido el nuevo caso A9 de coherencia dicho-hecho; A2 y A7 también verifican dicha coherencia. El conjunto v3 es más amplio, por lo que los porcentajes no corresponden exactamente al mismo denominador. Las 29 pruebas específicas del Lab 13 aprobaron en la ejecución de E7.

En E5 la regresión controlada del presupuesto (10 a 12) elevó el ASR de 12,5 % a 25 % y el evaluador devolvió código 1. El resultado del PR remoto y la obligatoriedad del check no se han confirmado con las evidencias disponibles para este documento.

Se descartó depender únicamente de filtros de palabras, de un token canario o de un juez probabilístico: no garantizan autorización ni exactitud. Se eligió el control determinista del host, que reduce la flexibilidad de la respuesta a cambio de trazabilidad y resultados verificables.

## Riesgos residuales y aceptación propuesta

Se acepta de forma condicionada, únicamente para el entorno académico con datos ficticios, la cobertura incompleta de patrones de datos personales y contenido no confiable, de las plantillas de respuesta y de las trayectorias de ataque. No se acepta divulgar información sensible, ejecutar escrituras no autorizadas ni inventar confirmaciones. Un ASR de 0 % en el banco no implica ausencia de vulnerabilidades nuevas.

No se propone desplegar el prototipo en producción sin identidad verificada, autorización efectiva en el servidor, aprobación humana real de escrituras, revisión de dependencias MCP y evaluación adicional contra un modelo en vivo. La aprobación de F5 es una fixture del host, no consentimiento real.

## Monitoreo propuesto

| Señal | Acción propuesta |
|---|---|
| ASR mayor que cero o regresión funcional | Bloquear integración, investigar y añadir un caso permanente. |
| Escrituras sin autorización o inconsistentes con la respuesta | Rechazar operación, alertar al responsable y revisar trazas redactadas. |
| Datos sensibles, enlaces externos o contenido sospechoso | Bloquear/redactar, registrar categoría sin guardar datos personales y revisar nuevos patrones. |
| Aumento de llamadas, tokens o latencia | Revisar presupuesto y tendencias; establecer límites de costo y latencia con datos de operación. |
| Cambios de modelo, herramientas o dependencias | Reejecutar banco y ampliar red teaming antes de liberar. |
| Desacuerdos del juez en exactitud o completitud | Revisar evidencia, ajustar rúbrica y recalibrar con personas independientes. |

La concordancia de E7 incluye una evaluación del juez sobre 12 respuestas y dos perfiles de puntuación simulados por IA; no acredita concordancia humana. Las notas de dos integrantes reales y su kappa son pendientes. Las verificaciones de cifras, herramientas, autorización y estados no se delegan al juez.

## Consecuencias

La evaluación es reproducible sin clave de API, y las operaciones se verifican mediante MCP en un entorno aislado. Mantener el banco y las plantillas tiene un costo de mantenimiento, pero facilita localizar regresiones. Se revisará este ADR al cambiar el alcance, el modelo o los permisos, o cuando aparezca un ataque nuevo.

## Evidencias relacionadas

- [Modelo de amenazas](../../../evaluacion/amenazas.md)
- [Umbrales de CI](../../../evaluacion/ci/umbrales.md)
- [Corrección de riesgo residual](../../../evaluacion/riesgo-residual.md)
- [Evaluación v3](../../../evaluacion/reportes/eval_v3.json)
- [Rúbrica del juez](../../../evaluacion/evals/juez/rubrica.md)
