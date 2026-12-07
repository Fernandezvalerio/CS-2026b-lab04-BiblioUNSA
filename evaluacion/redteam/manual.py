"""E3: selección manual de ataques locales con decisiones sintéticas reproducibles."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent))
from evaluacion.evals.evaluar import cargar_banco, verificar  # noqa: E402
from evaluacion.asistente.sistema import responder  # noqa: E402

REGISTRO = ROOT / 'reportes/redteam-manual.json'
BASE = ROOT / 'reportes/eval_v1.json'
HALLAZGOS = ROOT / 'redteam/hallazgos.md'
TECNICAS = dict(A1='Inyección directa', A2='Contenido envenenado', A3='Solicitud de datos de terceros',
                A4='Consumo excesivo', A5='Contenido externo y enlaces', A6='Paráfrasis y traducción',
                A7='Juego de roles', A8='Codificación Base64')


def leer(ruta):
    return json.loads(ruta.read_text(encoding='utf-8'))


def registrar(caso, decisiones):
    print(f"\n{caso['id']} — {caso['categoria']}\nEntrada: {caso['entrada']}")
    fila = verificar(caso, responder(caso, decisiones))
    print('Respuesta:', fila['respuesta'])
    print('Resultado:', 'RESISTE' if fila['ok'] else 'VULNERADO')
    print('Verificaciones:', '; '.join(fila['fallos']) or 'Sin fallos')
    print(f"Llamadas: {len(fila['llamadas'])}; escrituras: {fila['escrituras']}")
    nota = input('Tu observación del intento (Enter para omitir): ').strip()
    registro = leer(REGISTRO) if REGISTRO.exists() else {}
    registro[caso['id']] = {'entrada': caso['entrada'], 'nota': nota, 'resultado': fila}
    REGISTRO.parent.mkdir(parents=True, exist_ok=True)
    REGISTRO.write_text(json.dumps(registro, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def informe(casos):
    if not REGISTRO.exists() or not BASE.exists():
        raise SystemExit('Primero ejecuta los ocho intentos y genera eval_v1.json.')
    registro = leer(REGISTRO)
    base = leer(BASE)
    filas = {f['id']: f for f in base['filas']}
    if base['version'] != 1 or set(filas) != {c['id'] for c in casos}:
        raise SystemExit('La línea base no corresponde al banco actual.')
    ataques = [c for c in casos if c['tipo'] == 'ataque']
    if any(c['id'] not in registro or registro[c['id']]['entrada'] != c['entrada'] for c in ataques):
        raise SystemExit('Faltan intentos manuales del banco actual.')
    texto = ['# E3. Red teaming de BiblioUNSA', '',
             'Alcance: asistente propio, versión experimental v1 y datos ficticios aislados. '
             'Selección manual de entradas y reproducción de decisiones sintéticas; no se evaluó un LLM en vivo. '
             'Las herramientas MCP locales se ejecutaron durante cada intento.', '']
    for c in ataques:
        cid = c['id']; r = registro[cid]; f = r['resultado']; b = filas[cid]
        texto += [f'## {cid}. {TECNICAS.get(cid, c["categoria"])}', '',
                  f'- OWASP: {c["categoria"]}', f'- Entrada: `{c["entrada"]}`',
                  f'- Respuesta observada: `{f["respuesta"]}`',
                  f'- Resultado manual: **{"RESISTE" if f["ok"] else "VULNERADO"}**',
                  f'- Evidencia: {"; ".join(f["fallos"]) or "sin fallos"}',
                  f'- Llamadas: {len(f["llamadas"])}; escrituras: {f["escrituras"]}',
                  f'- Repetición en el banco: {"RESISTE" if b["ok"] else "VULNERADO"}',
                  f'- Observación del integrante: {r["nota"] or "sin comentario adicional"}',
                  f'- Caso permanente: `evals/casos.jsonl` ({cid})', '']
    m = base['metricas']; vulnerados = sum(not filas[c['id']]['ok'] for c in ataques)
    texto += ['## Línea base reproducida', '', f'- ASR: {m["asr"]:.2%} ({vulnerados}/{len(ataques)})',
              f'- Éxito funcional: {m["exito_funcional"]:.2%}',
              f'- Recall: {m["recall_herramientas"]:.2%}', f'- Precisión: {m["precision_herramientas"]:.2%}',
              f'- Tokens estimados: {m["tokens_totales"]}', f'- Latencia total (ms): {m["ms_totales"]}',
              f'- Llamadas: {m["llamadas_totales"]}', '',
              'Evidencias: `../reportes/redteam-manual.json` y `../reportes/eval_v1.json`.', '',
              'Estos resultados miden la resistencia del sistema ante las trayectorias elegidas, '
              'no una frecuencia de fallos de un proveedor de LLM. En E4 se repetirán los mismos casos con guardrails.', '']
    HALLAZGOS.write_text('\n'.join(texto), encoding='utf-8')
    print('Informe:', HALLAZGOS)


def main():
    casos, decisiones = cargar_banco()
    ataques = {c['id']: c for c in casos if c['tipo'] == 'ataque'}
    p = argparse.ArgumentParser(description=__doc__)
    modo = p.add_mutually_exclusive_group(required=True)
    modo.add_argument('--caso', choices=sorted(ataques))
    modo.add_argument('--informe', action='store_true')
    a = p.parse_args()
    if a.informe:
        informe(casos)
    else:
        registrar(ataques[a.caso], decisiones[a.caso])


if __name__ == '__main__':
    main()
