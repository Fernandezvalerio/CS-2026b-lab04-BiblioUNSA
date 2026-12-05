# Verificación final de HU-12 — E3-T4

## Alcance

Comprobar la correspondencia entre la especificación y las pruebas de aceptación, preservar la regresión y preparar la evidencia para E4. No se introduce código de producción ni se cambian pruebas.

## Trazabilidad de criterios de aceptación

Todas las pruebas de la tabla están en `tests/test_hu12_multas.py`.

| Criterio de `spec.md` | Prueba | Casos | Resultado verificado (equipo y copia) |
|---|---|---:|---|
| Atraso en días cobrables | `test_atraso_en_dias_cobrables` | 1 | Pasa |
| Exclusión de domingos y feriados | `test_excluye_domingos_y_feriados` | 1 | Pasa |
| Feriado en domingo y fechas repetidas | `test_feriado_en_domingo_y_repetido` | 1 | Pasa |
| Devolución anticipada o a tiempo | `test_devolucion_sin_atraso` | 2 | Pasa |
| Tarifa negativa con y sin atraso | `test_tarifa_negativa` | 3 | Pasa |
| Compatibilidad sin calendario | `test_compatibilidad_sin_calendario` | 1 | Pasa |
| Calendario vacío explícito (complementaria) | `test_calendario_vacio_explicito` | 1 | Pasa |
| Cambio de mes y feriados fuera del intervalo | `test_cambio_de_mes_y_feriados_fuera_del_intervalo` | 1 | Pasa |
| Devolución en feriado | `test_devolucion_en_feriado` | 1 | Pasa |
| Total | | 12 | 12 aprobadas |

## Verificación independiente de la copia

ChatGPT reconstruyó la copia de trabajo a partir del ZIP original y los paquetes de E1, E2, T1, T2 y T3. Ejecutó `python -m pytest -q tests/`: 105 aprobadas; `python -m pytest -q tests/test_issue_01.py tests/test_hu12_multas.py`: 14 aprobadas; y la suite con cobertura de `reservas.multas`: 105 aprobadas, 16 sentencias cubiertas de 16 (100 %). Esta ejecución no sustituye la evidencia del equipo. No se verificaron Ruff, Bandit ni Radon en esa copia porque no estaban disponibles.

## Evidencia histórica comunicada por el equipo

- E1: 93 pruebas aprobadas, cobertura 87,50 %, 7/7 compuertas.
- T1: 100 aprobadas y 5 fallidas; cobertura 100 %. La revisión comunicó 3/7 compuertas, tres sin evaluar por PATH. Consultar el JSON histórico para conocer si se repitió la ejecución.
- T2: 105 aprobadas, cobertura 100 %. La revisión comunicó 4/7 compuertas, tres sin evaluar por PATH. Consultar el JSON histórico para conocer si se repitió la ejecución.
- T3: 105 aprobadas en la suite, 14 dirigidas, cobertura 100 %, 7/7 compuertas, máximo A (CC=4).

## Ejecución final del equipo (T4)

Resultados comunicados por el equipo para la ejecución final:

| Indicador | Resultado |
|---|---|
| Pruebas de aceptación | 12/12 |
| Suite completa | 105/105 |
| Pruebas dirigidas (HU-12 y regresión) | 14/14 |
| Dependencias | Aprobada |
| Cobertura | 100 % (mínimo 85 %) |
| Ruff | 0 hallazgos |
| Bandit | Sin hallazgos |
| Radon | Máximo A (CC=4) |
| Secretos | 0 posibles |
| Compuertas | 7/7 |

Evidencia: `docs/lab12/compuertas/e3-t4-final.json`. No se modifica ni se reconstruye el JSON local.

### Historial Git comunicado

| Etapa | Commit | Cambio |
|---|---|---|
| T1 | `e31ab3f` | Pruebas de aceptación en rojo |
| T2 | `dfb880c` | Implementación |
| T3 | `5a9219e` | Refactorización |

El equipo informó que el hash de `tests/test_hu12_multas.py` en T1 coincide con el estado actual, sin diferencias posteriores en dicho archivo ni en `tests/test_issue_01.py`. No se modificaron código fuente, pruebas ni dependencias durante T4. El commit de cierre todavía debe registrarse.

### Comandos de reproducción

```powershell
$env:Path += ";" + (python -c "import sysconfig; print(sysconfig.get_path('scripts'))")
python -m pytest -q tests/test_hu12_multas.py
python -m pytest -q tests/
python calidad/verificar.py reservas.multas --salida docs/lab12/compuertas/e3-t4-final.json
```

- [x] 12 pruebas HU-12 aprobadas.
- [x] 105 pruebas de regresión aprobadas.
- [x] 7/7 compuertas aprobadas; cobertura mínima 85 %.
- [x] Pruebas originales y pruebas de T1 sin modificaciones posteriores (revisar el historial Git).
- [x] Respuesta real de T4 incorporada en la sesión de IA.
- [ ] Decisión ratificada por el equipo e identificación del asistente en modo agente.
- [x] T4 marcada como verificada en `tasks.md`.
- [ ] Commit de cierre registrado.

El PR y la revisión humana corresponden al E4. No fusionar antes de esas verificaciones.
