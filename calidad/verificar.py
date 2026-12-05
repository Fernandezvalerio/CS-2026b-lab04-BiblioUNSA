"""Ocho compuertas de calidad de un módulo Python de BiblioUNSA.

Uso: python calidad/verificar.py reservas.multas
     python calidad/verificar.py borrador_ia.multas --tests tests/test_hu12_multas.py
"""
import argparse
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
UMBRAL_COBERTURA = 85
UMBRAL_RAMAS = 85
APROBADAS = {
    linea.strip()
    for linea in (RAIZ / "calidad/dependencias_aprobadas.txt").read_text(encoding="utf-8").splitlines()
    if linea.strip() and not linea.strip().startswith("#")
}


def resultado(ok, detalle, valor=None):
    return {"ok": bool(ok), "detalle": detalle, "valor": valor}


def correr(comando, modulo):
    env = os.environ.copy()
    env["PYTHONPATH"] = os.pathsep.join([str(RAIZ / "src"), str(RAIZ), env.get("PYTHONPATH", "")])
    env["MODULO"] = modulo
    return subprocess.run(comando, cwd=RAIZ, env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=180)


def localizar(modulo):
    if not all(parte.isidentifier() for parte in modulo.split(".")):
        raise ValueError("Nombre de módulo inválido")
    ruta = Path(*modulo.split(".")).with_suffix(".py")
    for base in (RAIZ / "src", RAIZ):
        archivo = base / ruta
        if archivo.is_file():
            return archivo.resolve()
    raise ValueError(f"No existe el módulo {modulo}")


def g_dependencias(archivo):
    arbol = ast.parse(archivo.read_text(encoding="utf-8"))
    usados = set()
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Import):
            usados.update(alias.name.split(".")[0] for alias in nodo.names)
        elif isinstance(nodo, ast.ImportFrom) and not nodo.level and nodo.module:
            usados.add(nodo.module.split(".")[0])
    malos = sorted(usados - APROBADAS)
    detalle = f"No aprobadas: {', '.join(malos)}" if malos else f"{len(usados)} importaciones aprobadas"
    return resultado(not malos, detalle, len(malos))


def g_pruebas(modulo, archivo, tests):
    # Cada ejecución usa cobertura aislada: no puede reutilizar resultados viejos.
    with tempfile.TemporaryDirectory() as temporal:
        reporte = Path(temporal) / "coverage.json"
        r = correr([sys.executable, "-m", "pytest", "-q", "--color=no", "-p", "no:cacheprovider",
                    *tests, f"--cov={modulo}", "--cov-branch", f"--cov-report=json:{reporte}"], modulo)
        lineas = r.stdout.strip().splitlines()
        resumen = lineas[-1] if lineas else "Sin salida de pytest"
        pasadas = re.search(r"(\d+) passed", resumen)
        pruebas = resultado(r.returncode == 0 and bool(pasadas),
                            f"{resumen} (salida {r.returncode})", int(pasadas[1]) if pasadas else 0)
        if not pruebas["ok"]:
            print(r.stdout, r.stderr, sep="\n")
        cobertura = resultado(False, "No hay cobertura válida del módulo")
        ramas = resultado(False, "No hay cobertura de ramas válida del módulo")
        if reporte.is_file():
            datos = json.loads(reporte.read_text(encoding="utf-8"))["files"]
            for nombre, valores in datos.items():
                if (RAIZ / nombre).resolve() == archivo:
                    resumen_cov = valores["summary"]
                    total_lineas = resumen_cov["num_statements"]
                    porcentaje = 100 * resumen_cov["covered_lines"] / total_lineas if total_lineas else 100.0
                    cobertura = resultado(porcentaje >= UMBRAL_COBERTURA,
                                          f"{porcentaje:.2f} % (mínimo {UMBRAL_COBERTURA} %)", porcentaje)
                    total_ramas = resumen_cov["num_branches"]
                    cubiertas = resumen_cov["covered_branches"]
                    porcentaje_ramas = 100 * cubiertas / total_ramas if total_ramas else 100.0
                    detalle_ramas = (f"{porcentaje_ramas:.2f} % ({cubiertas}/{total_ramas}; "
                                     f"mínimo {UMBRAL_RAMAS} %)") if total_ramas else "Sin ramas medibles (100 %)"
                    ramas = resultado(porcentaje_ramas >= UMBRAL_RAMAS, detalle_ramas, porcentaje_ramas)
                    break
        return pruebas, cobertura, ramas


def ejecutar_herramienta(nombre, argumentos, modulo, codigos_validos):
    # No se da por aprobada una herramienta ausente, fallida o con salida inválida.
    ejecutable = shutil.which(nombre)
    if ejecutable is None:
        raise RuntimeError(f"{nombre} no está instalado o no está en PATH")
    r = correr([ejecutable, *argumentos], modulo)
    if r.returncode not in codigos_validos or not r.stdout.strip():
        raise RuntimeError(f"{nombre}: ejecución inválida (salida {r.returncode}): {r.stderr.strip()[:200]}")
    return json.loads(r.stdout), r.returncode


def g_ruff(archivo, modulo):
    datos, codigo = ejecutar_herramienta("ruff", ["check", "--output-format=json", str(archivo)], modulo, {0, 1})
    if not isinstance(datos, list):
        raise ValueError("Salida Ruff inválida")
    return resultado(codigo == 0 and not datos, f"{len(datos)} hallazgo(s)", len(datos))


def g_bandit(archivo, modulo):
    datos, codigo = ejecutar_herramienta("bandit", ["-q", "-f", "json", str(archivo)], modulo, {0, 1})
    hallazgos = datos["results"]
    if datos.get("errors"):
        raise RuntimeError("Bandit no pudo analizar todo el archivo")
    detalle = ", ".join(sorted({f"{x['test_id']} ({x['issue_severity']})" for x in hallazgos}))
    return resultado(codigo == 0 and not hallazgos, detalle or "Sin hallazgos", len(hallazgos))


def bloques_radon(bloques):
    for bloque in bloques:
        yield bloque
        yield from bloques_radon(bloque.get("methods", []))
        yield from bloques_radon(bloque.get("closures", []))


def g_radon(archivo, modulo):
    datos, _ = ejecutar_herramienta("radon", ["cc", "-j", str(archivo)], modulo, {0})
    if not isinstance(datos, dict):
        raise ValueError("Salida Radon inválida")
    bloques = []
    for valores in datos.values():
        if not isinstance(valores, list):
            raise ValueError("Radon no pudo analizar el archivo")
        bloques.extend(bloques_radon(valores))
    peor = max((b["rank"] for b in bloques), default="A")
    cc = max((b["complexity"] for b in bloques), default=0)
    return resultado(peor in ("A", "B"), f"Máximo {peor} (CC={cc})", cc)


def g_secretos(archivo):
    texto = archivo.read_text(encoding="utf-8")
    patron = r"sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|(?i:api[_-]?key|password|token|secret)\s*=\s*['\"][^'\"]+"
    hallados = re.findall(patron, texto)
    return resultado(not hallados, f"{len(hallados)} posible(s) secreto(s)", len(hallados))


def segura(funcion, *args):
    try:
        return funcion(*args)
    except (OSError, ValueError, KeyError, TypeError, SyntaxError, RuntimeError, subprocess.SubprocessError) as error:
        return resultado(False, f"No evaluada: {error}")


def verificar(modulo, tests, salida):
    archivo = localizar(modulo)
    try:
        pruebas, cobertura, ramas = g_pruebas(modulo, archivo, tests)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        pruebas = cobertura = ramas = resultado(False, f"No evaluada: {error}")
    compuertas = {
        "Dependencias aprobadas": segura(g_dependencias, archivo),
        "Pruebas": pruebas,
        "Cobertura": cobertura,
        "Cobertura de ramas": ramas,
        "Ruff (estilo y errores)": segura(g_ruff, archivo, modulo),
        "Bandit (seguridad)": segura(g_bandit, archivo, modulo),
        "Radon (complejidad)": segura(g_radon, archivo, modulo),
        "Secretos en el código": segura(g_secretos, archivo),
    }
    print(f"\nCompuertas de calidad · {modulo}")
    for nombre, dato in compuertas.items():
        estado = "PASA" if dato["ok"] else "FALLA"
        print(f"  [{estado}] {nombre:<25} {dato['detalle']}")
    aprobadas = sum(dato["ok"] for dato in compuertas.values())
    print(f"  Resultado: {aprobadas}/{len(compuertas)} compuertas aprobadas")
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(json.dumps(compuertas, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"  Evidencia: {salida}")
    return aprobadas == len(compuertas)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modulo")
    parser.add_argument("--tests", nargs="+", default=["tests/"])
    parser.add_argument("--salida", type=Path)
    args = parser.parse_args()
    salida = args.salida or RAIZ / "docs/lab12/compuertas" / f"calidad_{args.modulo}.json"
    try:
        return 0 if verificar(args.modulo, args.tests, salida) else 1
    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
