# E6. Mini experimento de productividad

Se compararon dos tareas pequeñas de BiblioUNSA mediante un diseño cruzado: contar préstamos vencidos (T-A) y ejemplares disponibles (T-B).
Participaron dos integrantes, cada uno con una tarea con GitHub Copilot y otra sin IA, aplicando cinco pruebas por tarea y las mismas ocho compuertas.
Los tiempos con IA fueron 0.40 y 0.51 minutos; sin IA, 3.00 y 1.60 minutos, incluyendo la corrección de T-B del integrante 1.
El tiempo promedio fue 0.455 minutos con IA (27.3 s) y 2.30 minutos sin IA (138 s).
La reducción observada fue de 80.22 % respecto al promedio sin IA; el ahorro acumulado fue de 3.69 minutos.
Con IA se aprobaron 16 de 16 compuertas al primer intento y sin IA, 15 de 16; al finalizar se reportaron 32 de 32 aprobadas.
El primer intento de T-B sin IA del integrante 1 falló en cuatro pruebas por un único defecto: se trató una tupla como diccionario; el segundo intento pasó las cinco pruebas.
No se reportaron fallos de pruebas en las otras tres ejecuciones. Los defectos encontrados en revisión humana posterior aún deben registrarse por separado.
Ambos integrantes confirmaron comprender sus soluciones con IA; el integrante 2 también confirmó su solución sin IA. Falta la confirmación de T-B del integrante 1.
La dirección del resultado coincide con las ganancias de productividad percibidas que recoge DORA 2025, aunque no son mediciones directamente comparables.
En METR 2025, desarrolladores experimentados tardaron 19 % más con IA en tareas de repositorios maduros, a diferencia de lo observado aquí.
La muestra de dos personas, las tareas pequeñas, el posible efecto de aprendizaje, el orden de ejecución (IA primero) y la precisión del cronometraje limitan la interpretación.
Por ello, los resultados favorecen el uso de IA en estas tareas concretas, pero no permiten generalizar la reducción a todo el proyecto.

## Registro de evidencias

| Ejecución | Evidencia de compuertas | Tiempo (min) |
|---|---|---:|
| I1 T-A con IA | `compuertas/e6-ta-i1-intento1.json` | 0.40 |
| I1 T-B sin IA | `compuertas/e6-tb-i1-intento1.json`, `compuertas/e6-tb-i1-intento2.json` | 3.00 |
| I2 T-B con IA | `compuertas/e6-tb-i2-intento1.json` | 0.51 |
| I2 T-A sin IA | `compuertas/e6-ta-i2-intento1.json` | 1.60 |

Los tiempos y las compuertas se basan en las salidas y mediciones comunicadas por los integrantes; las dos últimas ejecuciones se registran según sus reportes. No se han reconstruido los JSON ni las soluciones que no se recibieron. Conservar los archivos originales generados localmente.

## Revisión cruzada pendiente de confirmar

Cada integrante debe revisar las dos funciones del otro y registrar en `experimento.csv` la cantidad de defectos reales encontrados en esa revisión posterior (0 si efectivamente no encontró ninguno). Los defectos en pruebas se mantienen en una columna independiente; no deben confundirse con los de revisión. Confirmar si el integrante 1 comprende su solución T-B sin IA. No sustituir los campos pendientes por valores supuestos.

Referencias de contraste: guía del Lab 12, sección 1.6 (DORA 2025 y Becker et al., METR 2025).
