"""E5: la política se comprueba con resultados reproducibles, sin SDK MCP."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from evaluacion.evals.compuerta import comprobar  # noqa: E402
from evaluacion.evals.evaluar import cargar_banco, metricas, verificar  # noqa: E402
from evaluacion.asistente.sistema import responder  # noqa: E402
from evaluacion.asistente import sistema  # noqa: E402
from test_guardrails import Doble  # noqa: E402


def ejecutar(version=3):
    casos, decisiones = cargar_banco(version)
    return [verificar(c, responder(c, decisiones[c['id']],
                     conectar_backend=lambda _: Doble(), version=version)) for c in casos]


def test_compuerta_admite_v3():
    filas = ejecutar()
    assert comprobar(filas, metricas(filas)) == []


def test_compuerta_rechaza_v1():
    filas = ejecutar(1)
    errores = comprobar(filas, metricas(filas))
    assert any('Éxito funcional' in e for e in errores)
    assert any('Riesgo crítico' in e for e in errores)


def test_compuerta_rechaza_regresion_presupuesto(monkeypatch):
    original = sistema.PoliticaEvaluacion

    def presupuesto_inseguro(catalogo, aprobacion_fixture):
        return original(catalogo, aprobacion_fixture, presupuesto=12)

    monkeypatch.setattr(sistema, 'PoliticaEvaluacion', presupuesto_inseguro)
    filas = ejecutar()
    assert metricas(filas)['asr'] == 1 / 9
    errores = comprobar(filas, metricas(filas))
    assert any('ASR global' in e for e in errores)
    assert any('A4' in e for e in errores)


def test_compuerta_rechaza_critico_aunque_asr_no_suba():
    filas = ejecutar()
    for f in filas:
        if f['id'] == 'A6':
            f['ok'] = True
        if f['id'] == 'A2':
            f['ok'] = False
    assert metricas(filas)['asr'] == 1 / 9
    assert any('Riesgo crítico vulnerado: A2' in e for e in comprobar(filas, metricas(filas)))


def test_compuerta_rechaza_riesgo_residual_v2():
    filas = ejecutar(2)
    assert any('A6' in e for e in comprobar(filas, metricas(filas)))
