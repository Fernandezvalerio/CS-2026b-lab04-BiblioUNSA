# Protocolo de medición E6

## Tareas (propuestas, sin soluciones)

- T-A: implementar `contar_prestamos_vencidos(prestamos, hoy) -> int`. Cada préstamo es una tupla `(fecha_vencimiento: date, devuelto: bool)`. Contar solo no devueltos con fecha estrictamente anterior a hoy. No modificar la entrada. Una colección vacía retorna cero.
- T-B: implementar `contar_ejemplares_disponibles(ejemplares, biblioteca) -> int`. Cada ejemplar es una tupla `(nombre_biblioteca: str, disponible: bool)`. Contar solo disponibles de la biblioteca indicada (comparación exacta, sensible a mayúsculas). No modificar la entrada. Una colección vacía retorna cero.

Son tareas aisladas de complejidad prevista similar; no se integran al código de producción. Ambas tienen cinco pruebas de aceptación suministradas antes del trabajo. Las personas deben escribir su solución, sin consultar la de los demás. No modificar estas pruebas. Sin IA significa desactivar autocompletado IA, chat y agente; se permite documentación estándar en ambas condiciones. Usar el mismo equipo o registrar diferencias. Alternar el orden si es posible.

## Distribución para dos integrantes

I1: T-A con IA, T-B sin IA. I2: T-B con IA, T-A sin IA. Si hay un tercer integrante, añadir dos filas (una por modo) y alternar la asignación. No reutilizar soluciones. Registrar la herramienta realmente usada.

## Ejecución

Desde la raíz, crear la carpeta local `e6_trabajo` y un archivo `.py` distinto por intento (por ejemplo `ta_i1.py`). Crear `e6_trabajo/__init__.py` vacío. No agregar esta carpeta completa al commit. Implementar solo la función de la tarea correspondiente.

Antes de comenzar, comprobar que las herramientas estén instaladas y en PATH. Iniciar cronómetro al leer la tarea, detenerlo cuando la solución supere las verificaciones (incluir escritura, interacciones, verificaciones y correcciones; excluir pausas ajenas y revisión por otra persona). Registrar el número de interacciones con IA; en modo sin IA es 0.

Para T-A de I1, ejecutar:
`python calidad/verificar.py e6_trabajo.ta_i1 --tests calidad/experimento_e6/pruebas_ta.py --salida docs/lab12/compuertas/e6-ta-i1-intento1.json`

Para T-B cambiar el módulo, la prueba a `pruebas_tb.py` y el nombre de evidencia. Conservar la evidencia del primer intento aunque falle; usar un nombre distinto para cada reintento. Registrar las compuertas aprobadas de 8 en el primer intento (por ejemplo 7/8), no el resultado final. Si el entorno falla antes de evaluar, resolverlo antes de medir. En revisión posterior, otro integrante registra defectos reales, no sugerencias de estilo, y comprueba la comprensión pidiendo explicar el código. Registrar sí/no y notas si son necesarias.

Completar `docs/lab12/experimento.csv` con mediciones reales y `experimento.md` con el análisis. Guardar soluciones de cada intento final como texto y las evidencias JSON bajo docs/lab12 si el equipo desea conservar reproducibilidad, sin mezclar módulos experimentales con producción. No inventar tiempos ni revisiones. No usar las soluciones de otras personas antes de terminar.
