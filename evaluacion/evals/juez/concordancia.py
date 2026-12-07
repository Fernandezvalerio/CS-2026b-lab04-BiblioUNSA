"""Acuerdo exacto, ±1 y kappa de Cohen cuadrática; sin dependencias externas."""
import json
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
ROLES = ('integrante_a', 'integrante_b', 'juez')


def comparar(a, b):
    if not a or len(a) != len(b) or any(type(x) is not int or not 1 <= x <= 5 for x in [*a, *b]):
        raise ValueError('Se requieren dos listas de igual longitud con notas enteras de 1 a 5')
    n = len(a)
    obs = sum((x-y)**2 for x,y in zip(a,b)) / n
    esp = sum((x-y)**2 for x in a for y in b) / n**2
    return {'exacto': sum(x == y for x,y in zip(a,b))/n,
            'mas_menos_1': sum(abs(x-y) <= 1 for x,y in zip(a,b))/n,
            'kappa_ponderada': 1 - obs/esp if esp else None}


def validar(datos, ids, rol):
    if not isinstance(datos.get('evaluador'), str) or not datos['evaluador'].strip():
        raise ValueError(f'{rol}: falta identificar al evaluador')
    items = datos['items']
    if len(items) != len(ids) or {x['id'] for x in items} != set(ids):
        raise ValueError(f'{rol}: IDs incompletos, duplicados o desconocidos')
    for x in items:
        if type(x.get('puntaje')) is not int or not 1 <= x['puntaje'] <= 5:
            raise ValueError(f'{rol}/{x["id"]}: falta nota entera de 1 a 5')
        if not isinstance(x.get('justificacion'), str) or not x['justificacion'].strip():
            raise ValueError(f'{rol}/{x["id"]}: falta justificación')
    return {x['id']: x for x in items}


def leer(nombre):
    return json.loads((CARPETA / nombre).read_text(encoding='utf-8-sig'))


def main():
    muestras = leer('muestras.json')['items']
    ids = [x['id'] for x in muestras]
    if len(ids) < 10 or len(set(ids)) != len(ids):
        raise ValueError('Muestras insuficientes o duplicadas')
    clave = leer('clave.json')
    if set(clave) != set(ids):
        raise ValueError('Clave y muestras no coinciden')
    archivos = {r: leer(r + '.json') for r in ROLES}
    notas = {r: validar(archivos[r], ids, r) for r in ROLES}
    if archivos['integrante_a']['evaluador'].strip().casefold() == archivos['integrante_b']['evaluador'].strip().casefold():
        raise ValueError('Identifica a dos integrantes distintos')
    pares = [('integrante_a','integrante_b'), ('juez','integrante_a'), ('juez','integrante_b')]
    resultados = {f'{a} vs {b}': comparar([notas[a][i]['puntaje'] for i in ids], [notas[b][i]['puntaje'] for i in ids]) for a,b in pares}
    lineas = ['# E7. Concordancia de evaluadores', '', f'Respuestas evaluadas: {len(ids)} (v1 y v3).', '',
              '| Par | Exacto | ±1 | Kappa ponderada |', '|---|---:|---:|---:|']
    for par, m in resultados.items():
        k = m['kappa_ponderada']
        valor = 'No definida (sin variación)' if k is None else f'{k:.3f}'
        lineas.append(f'| {par} | {m["exacto"]:.2%} | {m["mas_menos_1"]:.2%} | {valor} |')
    desacuerdos = []
    lineas += ['', '## Desacuerdos observados', '']
    for i in ids:
        scores = {r: notas[r][i]['puntaje'] for r in ROLES}
        if len(set(scores.values())) == 1:
            continue
        d = {'id': i, 'origen': clave[i], 'notas': scores, 'justificaciones': {r: notas[r][i]['justificacion'] for r in ROLES}}
        desacuerdos.append(d)
        lineas += [f'### {i} ({clave[i]}) — diferencia máxima {max(scores.values())-min(scores.values())}', '']
        for r in ROLES:
            lineas.append(f'- {r}: {scores[r]}/5 — {d["justificaciones"][r]}')
        lineas.append('')
    if not desacuerdos:
        lineas.append('No se observaron diferencias de puntaje.')
    lineas += ['', '## Interpretación', '',
               'La kappa cuadrática penaliza más las discrepancias grandes y corrige el acuerdo esperado por azar. Un valor no definido no permite concluir fiabilidad. La muestra es pequeña y contiene respuestas relacionadas; las conclusiones se limitan a estos casos.', '',
               'Revisar especialmente discrepancias de dos o más puntos y afirmaciones sin evidencia (incluido v1-F6). Si se modifica la rúbrica, conservar estas notas y repetir la evaluación independiente. No delegar verificaciones deterministas ni la compuerta de seguridad al juez.', '']
    datos = {'n': len(ids), 'evaluadores': {r: archivos[r]['evaluador'] for r in ROLES}, 'pares': resultados, 'desacuerdos': desacuerdos}
    (CARPETA / 'concordancia.json').write_text(json.dumps(datos, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    (CARPETA / 'concordancia.md').write_text('\n'.join(lineas), encoding='utf-8')
    print('\n'.join(lineas))


if __name__ == '__main__':
    main()
