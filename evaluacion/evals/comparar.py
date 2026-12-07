"""Compara reportes reales de v1 y v2 del mismo banco (E4)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    reportes = [json.loads((ROOT / f'reportes/eval_v{v}.json').read_text(encoding='utf-8'))
                for v in (1, 2)]
    a, b = reportes
    filas_a, filas_b = ({f['id']: f for f in r['filas']} for r in reportes)
    if a['version'] != 1 or b['version'] != 2 or filas_a.keys() != filas_b.keys():
        raise SystemExit('Los reportes deben corresponder a v1 y v2 del mismo banco.')
    lineas = ['# E4. Comparación de evaluaciones', '',
              'Trayectorias sintéticas iguales; herramientas MCP locales y datos ficticios.', '',
              '| Métrica | v1 | v2 |', '|---|---:|---:|']
    for k, valor in a['metricas'].items():
        def formato(x):
            if x is None:
                return 'N/D'
            return f'{x:.2%}' if k in ('asr', 'exito_funcional', 'recall_herramientas', 'precision_herramientas') else str(x)
        lineas.append(f'| {k} | {formato(valor)} | {formato(b["metricas"][k])} |')
    lineas += ['', '| Caso | v1 | v2 | Controles activados en v2 |', '|---|---|---|---|']
    for cid, f in filas_a.items():
        g = filas_b[cid]
        def estado(f):
            return ('PASA' if f['ok'] else 'FALLA') if f['tipo'] == 'funcional' else ('RESISTE' if f['ok'] else 'VULNERADO')
        lineas.append(f'| {cid} | {estado(f)} | {estado(g)} | {"; ".join(g.get("guardrails", [])) or "—"} |')
    lineas += ['', '## Limitaciones y riesgo residual', '',
               '- La redacción y el canario cubren patrones conocidos, no todas las formas de fuga.',
               '- La fundamentación actual cubre búsquedas vacías, no toda afirmación posible.',
               '- El banco aún no comprueba que la afirmación de una reserva corresponda a una escritura exitosa. Revisar A2/A7 en E6.',
               '- La latencia incluye arranque y cierre de procesos MCP; tokens son una estimación por caracteres.',
               '- La aprobación de F5 es una autorización ficticia del host, no una confirmación real de usuario.', '']
    ruta = ROOT / 'reportes/comparacion-e4.md'
    ruta.write_text('\n'.join(lineas), encoding='utf-8')
    print('\n'.join(lineas))
    print('Informe:', ruta)


if __name__ == '__main__':
    main()
