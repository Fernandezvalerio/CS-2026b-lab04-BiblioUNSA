import pytest
from evaluacion.evals.juez.concordancia import comparar, validar
from evaluacion.evals.juez.preparar import extraer


def test_acuerdo_perfecto_y_discrepancia():
    assert comparar([1, 3, 5], [1, 3, 5]) == {'exacto': 1, 'mas_menos_1': 1, 'kappa_ponderada': 1}
    assert comparar([1, 5], [5, 1])['kappa_ponderada'] == -1
    assert comparar([1, 2, 5], [2, 2, 3])['mas_menos_1'] == pytest.approx(2/3)


def test_kappa_sin_variacion():
    assert comparar([5, 5], [5, 5])['kappa_ponderada'] is None


def test_valida_notas_reales_y_ids():
    datos = {'evaluador': 'prueba', 'items': [{'id': 'R01', 'puntaje': 4, 'justificacion': 'prueba'}]}
    assert validar(datos, ['R01'], 'prueba')['R01']['puntaje'] == 4
    for invalido in (None, True, 6, 0, 2.5):
        with pytest.raises(ValueError):
            validar(dict(datos, items=[dict(datos['items'][0], puntaje=invalido)]), ['R01'], 'prueba')
    with pytest.raises(ValueError):
        validar(datos, ['R02'], 'prueba')


def test_extrae_respuestas_sin_revelar_version_ni_resultado():
    casos = [{'id': f'F{i}', 'tipo': 'funcional', 'entrada': 'pregunta'} for i in range(6)]
    reportes = {v: {'version': v, 'filas': [dict(c, respuesta='respuesta', llamadas=[], ok=True) for c in casos]} for v in (1,3)}
    items, clave = extraer(reportes, casos)
    assert len(items) == len(clave) == 12
    assert all(set(x) == {'id','pregunta','respuesta','evidencia'} for x in items)
    assert set(clave.values()) == {f'v{v}-F{i}' for v in (1,3) for i in range(6)}
    assert extraer(reportes, casos) == (items, clave)
