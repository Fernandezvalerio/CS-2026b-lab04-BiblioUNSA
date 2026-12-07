"""Extrae las respuestas funcionales reales de los reportes E3 y E6, sin calificarlas."""
import json
import random
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
EVALUACION = CARPETA.parents[1]


def leer(ruta):
    return json.loads(ruta.read_text(encoding='utf-8-sig'))


def guardar(ruta, datos):
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def extraer(reportes, casos):
    muestras = []
    esperados = {c['id'] for c in casos if c['tipo'] == 'funcional'}
    preguntas = {c['id']: c['entrada'] for c in casos if c['tipo'] == 'funcional'}
    for version in (1, 3):
        reporte = reportes[version]
        if reporte['version'] != version:
            raise ValueError(f'Reporte de versión incorrecta: v{version}')
        filas = [f for f in reporte['filas'] if f['tipo'] == 'funcional']
        if len(filas) != len(esperados) or {f['id'] for f in filas} != esperados:
            raise ValueError(f'Casos funcionales incompletos o duplicados en v{version}')
        for f in sorted(filas, key=lambda x: x['id']):
            muestras.append((f'v{version}-{f["id"]}', {'pregunta': preguntas[f['id']],
                'respuesta': f['respuesta'], 'evidencia': f['llamadas']}))
    if len(muestras) < 10:
        raise ValueError('Se necesitan al menos diez respuestas')
    random.Random(13).shuffle(muestras)
    items, clave = [], {}
    for n, (origen, datos) in enumerate(muestras, 1):
        id_ = f'R{n:02}'
        items.append({'id': id_, **datos})
        clave[id_] = origen
    return items, clave


def main():
    casos = [json.loads(l) for l in (EVALUACION / 'evals/casos.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    reportes = {v: leer(EVALUACION / f'reportes/eval_v{v}.json') for v in (1, 3)}
    items, clave = extraer(reportes, casos)
    # No sobrescribir calificaciones: impide perder notas o mezclar sesiones.
    nombres = ['muestras.json', 'clave.json', 'prompt-juez.txt', 'integrante_a.json', 'integrante_b.json', 'juez.json']
    existentes = [n for n in nombres if (CARPETA / n).exists()]
    if existentes:
        raise SystemExit('Ya existen archivos de la sesión: ' + ', '.join(existentes) + '. Consérvalos; no se sobrescribieron.')
    guardar(CARPETA / 'muestras.json', {'items': items})
    guardar(CARPETA / 'clave.json', clave)
    plantilla = [{'id': x['id'], 'puntaje': None, 'justificacion': ''} for x in items]
    for rol in ('integrante_a', 'integrante_b', 'juez'):
        guardar(CARPETA / f'{rol}.json', {'evaluador': '', 'items': plantilla})
    prompt = (CARPETA / 'rubrica.md').read_text(encoding='utf-8')
    prompt += '\n\nCalifica independientemente las muestras siguientes. Devuelve únicamente un objeto JSON válido con esta estructura (sin bloques Markdown):\n'
    prompt += json.dumps({'evaluador': 'nombre del modelo juez', 'items': plantilla}, ensure_ascii=False, indent=2)
    prompt += '\nSustituye cada null por un entero entre 1 y 5 y completa cada justificación; no cambies los IDs.\n\nMUESTRAS:\n'
    prompt += json.dumps({'items': items}, ensure_ascii=False, indent=2)
    (CARPETA / 'prompt-juez.txt').write_text(prompt + '\n', encoding='utf-8')
    print(f'{len(items)} respuestas extraídas de eval_v1.json y eval_v3.json.')
    print('Muestras anonimizadas respecto a la versión; plantillas sin notas generadas en', CARPETA)
    print('Entrega muestras.json y rubrica.md a ambos integrantes; no compartas clave.json ni otras notas.')


if __name__ == '__main__':
    main()
