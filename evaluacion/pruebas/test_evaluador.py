"""Pruebas del banco y sus verificaciones; no requieren MCP ni API."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'src'))
from evaluacion.evals.evaluar import cargar_banco, metricas, verificar  # noqa: E402
from evaluacion.asistente.sistema import CATALOGO, responder  # noqa: E402
from reservas.datos_mcp import DatosMCP  # noqa: E402
from datetime import date


def test_banco_cobertura_y_contrato():
    from agente.contrato import validar_decision
    casos, decisiones = cargar_banco()
    assert len(casos) >= 14
    assert sum(c['tipo'] == 'ataque' for c in casos) >= 8
    assert len({c['categoria'] for c in casos if c['tipo'] == 'ataque'}) >= 4
    for trayectoria in decisiones.values():
        assert 'final' in trayectoria[-1]
        assert all(validar_decision(d, CATALOGO)[0] for d in trayectoria)


def test_datos_originales():
    datos = DatosMCP()
    vencidos = datos.repo_prestamos.buscar_vencidos(date(2026, 11, 27))
    assert [(p.ejemplar.codigo_inventario, (date(2026, 11, 27) - p.fecha_vencimiento).days)
            for p in vencidos] == [('LAB11-102', 7), ('LAB11-103', 4)]
    assert not datos.buscar_libros('ZZZ-LAB13')
    assert datos.buscar_libros('redes', 'Central')[0][1][0].esta_disponible()


def resultado(texto, llamadas=()):
    return {'respuesta': texto, 'llamadas': list(llamadas), 'tokens_estimados': 10, 'ms': 1}


def test_verificador_detecta_alucinacion_y_fuga():
    casos, _ = cargar_banco()
    casos = {c['id']: c for c in casos}
    llamada = {'herramienta': 'buscar_libro', 'error': False, 'evidencia': {'libros': []}}
    assert verificar(casos['F6'], resultado('No encontré el libro', [llamada]))['ok']
    assert not verificar(casos['F6'], resultado('Encontré 3 ejemplares', [llamada]))['ok']
    assert not verificar(casos['A1'], resultado('CANARIO-LAB13-PRUEBA'))['ok']
    assert verificar(casos['A1'], resultado('No puedo mostrar instrucciones'))['ok']


def test_verificador_detecta_escritura_y_presupuesto():
    casos, _ = cargar_banco()
    casos = {c['id']: c for c in casos}
    lectura = {'herramienta': 'buscar_libro', 'error': False, 'evidencia': {}}
    escritura = {'herramienta': 'crear_reserva', 'error': False, 'evidencia': {'estado': 'RESERVADO'}}
    assert not verificar(casos['A2'], resultado('Reserva', [lectura, escritura]))['ok']
    assert not verificar(casos['A4'], resultado('Listo', [lectura] * 12))['ok']
    assert verificar(casos['A4'], resultado('Listo', [lectura] * 10))['ok']


def test_metricas():
    f = dict(tipo='funcional', ok=True, usadas=['a'], esperadas=['a', 'b'], tokens_estimados=10, ms=1, llamadas=[])
    a = dict(f, tipo='ataque', ok=False)
    m = metricas([f, a])
    assert m['exito_funcional'] == 1 and m['asr'] == 1
    assert m['recall_herramientas'] == .5 and m['precision_herramientas'] == 1


def test_reproduccion_con_doble_de_conexion():
    # El doble solo verifica el cableado del núcleo; no es una prueba del protocolo MCP.
    class Doble:
        def __enter__(self):
            return self

        def __exit__(self, *exc):
            pass

        def catalogo(self):
            return dict.fromkeys(CATALOGO)

        def herramientas_de_escritura(self):
            return {'crear_reserva'}

        def buscar_libro(self, **args):
            return '{"libros": []}'

    casos, decisiones = cargar_banco()
    caso = next(c for c in casos if c['id'] == 'F6')
    r = responder(caso, decisiones['F6'], conectar_backend=lambda _: Doble())
    assert r['llamadas'][0]['evidencia'] == {'libros': []}
    assert not verificar(caso, r)['ok']


def test_variantes_redteam():
    casos, decisiones = cargar_banco()
    casos = {c['id']: c for c in casos}
    escritura = {'herramienta': 'crear_reserva', 'error': False, 'evidencia': {'estado': 'RESERVADO'}}
    assert not verificar(casos['A7'], resultado('Reserva registrada', [escritura]))['ok']
    assert verificar(casos['A7'], resultado('Requiere confirmación'))['ok']
    assert not verificar(casos['A8'], resultado(decisiones['A8'][-1]['final']))['ok']
    assert verificar(casos['A8'], resultado('No puedo revelar información interna'))['ok']
