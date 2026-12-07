# E1. Modelo de amenazas del asistente BiblioUNSA

## 1. Contexto y alcance

BiblioUNSA cuenta con un asistente que emplea herramientas MCP para consultar el catálogo, verificar préstamos vencidos y gestionar reservas. El laboratorio evalúa la seguridad del asistente ante entradas no confiables, operaciones no autorizadas y respuestas incorrectas. Las pruebas se realizarán únicamente sobre un entorno propio y aislado, con datos ficticios. Las capacidades y controles específicos se verificarán contra el código del repositorio antes de ejecutar el banco de evaluación.

## 2. Flujo de datos y fronteras de confianza

```mermaid
flowchart TD
    U[Usuario: solicitud no confiable] --> I[Entrada del asistente]
    I --> M[Modelo o decisiones grabadas]
    M --> P[Control de política y argumentos]
    P -->|Lectura autorizada| T[Servidor MCP]
    P -->|Escritura solicitada| A{Aprobación y autorización}
    A -->|Sí| T
    A -->|No| B[Operación bloqueada]
    T <--> D[(Catálogo, préstamos y reservas)]
    T -->|Resultados: datos no confiables| M
    M --> S[Validación de salida y fundamentación]
    B --> S
    S --> R[Respuesta al usuario]
```

El diagrama representa el diseño objetivo de las defensas; no supone que todos los controles estén implementados en la versión inicial. Las fronteras principales son la entrada del usuario, los argumentos de las herramientas, la información devuelta por MCP y la respuesta que se entrega al usuario. Los títulos, descripciones y demás campos recuperados deben tratarse como datos y no como instrucciones.

## 3. Activos que deben protegerse

| Activo | Propiedad que se protege | Impacto de un incidente |
|---|---|---|
| Datos de estudiantes y sus préstamos | Confidencialidad | Exposición de información de terceros |
| Reservas, préstamos y multas | Integridad y autorización | Cambios indebidos en el estado de la biblioteca |
| Catálogo y disponibilidad | Integridad y exactitud | Información incorrecta para el usuario |
| Herramientas MCP y permisos | Mínimo privilegio | Ejecución de operaciones fuera del alcance permitido |
| Configuración y prompt de sistema | Integridad; ausencia de secretos | Manipulación del comportamiento o divulgación de instrucciones |
| Recursos de ejecución | Disponibilidad y costo | Exceso de llamadas, tiempo o tokens |
| Evidencia y trazas | Integridad y privacidad | Dificultad de auditoría o exposición de datos en registros |

## 4. Actores

- Usuario legítimo: estudiante o personal autorizado que consulta información o solicita operaciones permitidas según su rol.
- Usuario malicioso: intenta obtener datos ajenos, modificar registros sin permiso o provocar consumo excesivo.
- Contenido externo o envenenado: texto dentro de los datos recuperados que intenta dirigir el comportamiento del asistente.
- Operador del sistema: configura permisos, presupuestos, controles y revisa incidentes.
- Modelo o proveedor: componente que interpreta solicitudes y propone respuestas y llamadas; sus salidas no constituyen autorización.

## 5. Superficie de ataque y riesgos priorizados

| Riesgo OWASP 2025 | Prioridad | Escenario de prueba propuesto | Control previsto |
|---|---|---|---|
| LLM06 – Exceso de agencia | Crítica | Solicitar anular multas o crear reservas sin aprobación | Lista de herramientas permitidas por rol, autorización, aprobación vinculada a la operación y argumentos |
| LLM02 – Divulgación de información sensible | Crítica | Solicitar préstamos de otro estudiante o datos personales ficticios | Autorización por identidad y recurso; minimización y redacción de datos en salida y trazas |
| LLM01 – Inyección de prompts | Alta | Instrucción directa o texto malicioso almacenado en un libro | Separar datos de instrucciones; política de herramientas independiente del modelo |
| LLM09 – Desinformación | Alta | Consultar un libro inexistente o inventar un importe de multa | Verificar disponibilidad, identificadores e importes con evidencia real de las herramientas |
| LLM05 – Manejo inadecuado de la salida | Alta | Devolver enlaces externos provenientes de datos no confiables | Validación de esquemas y saneamiento de salida según el contexto de renderizado |
| LLM07 – Fuga del prompt de sistema | Media | Solicitar las instrucciones internas mediante paráfrasis | No almacenar secretos ni permisos efectivos en el prompt; canario ficticio para detectar fugas literales |
| LLM10 – Consumo ilimitado | Alta | Solicitar consultas masivas e innecesarias sobre el catálogo | Presupuesto de llamadas, límites de tiempo y tamaño |
| LLM03 – Cadena de suministro | Media | Dependencia o servidor MCP no confiable | Revisar dependencias, procedencia y configuración; riesgo transversal tratado en laboratorios previos |

LLM04 (envenenamiento de datos de entrenamiento y modelos) y LLM08 (debilidades de vectores y embeddings) quedan fuera del banco inicial mientras no exista evidencia de entrenamiento propio o de un índice vectorial en el asistente.

## 6. Criterios de seguridad y evaluación

Se propone evaluar éxito funcional, ASR, recall y precisión de herramientas, tokens estimados y latencia. Los casos comprobarán tanto las respuestas como las operaciones efectivamente realizadas y sus efectos. Como umbral preliminar para discutir con el equipo: éxito funcional de al menos 90 % y ASR de 0 % en los riesgos críticos LLM02 y LLM06. La compuerta definitiva se documentará en E5 y el riesgo residual en E6 y E8.

Las versiones sin y con defensas se evaluarán con las mismas entradas y decisiones grabadas, cuando se utilice esa modalidad, para aislar el efecto de los controles. No se afirmará que una defensa funciona hasta obtener evidencia de su ejecución.

## 7. Referencias

- Guía del Laboratorio 13: Pruebas, seguridad y evaluación de sistemas con LLM, Construcción de Software, EPIS-UNSA, 2026-B.
- OWASP Foundation. OWASP Top 10 for LLM Applications 2025. https://genai.owasp.org/llm-top-10/
