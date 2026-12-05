"""Compara el borrador real y la versión TDD con idénticas pruebas y compuertas."""
import argparse
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
EVIDENCIA = RAIZ / "docs/lab12/compuertas"
PRUEBAS = ["tests/test_hu12_multas.py", "tests/test_hu12_limites_fecha.py"]


def medir(modulo, nombre):
    salida = EVIDENCIA / nombre
    if salida.exists():
        salida.unlink()
    proceso = subprocess.run(
        [sys.executable, "calidad/verificar.py", modulo, "--tests", *PRUEBAS,
         "--salida", str(salida)], cwd=RAIZ, check=False,
    )
    if proceso.returncode not in (0, 1) or not salida.is_file():
        raise SystemExit(f"No se generó evidencia válida: {nombre}")
    return proceso.returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("borrador", type=Path, help="Ruta al multas.py generado en la rama descartable")
    args = parser.parse_args()
    origen = args.borrador.resolve()
    if origen == (RAIZ / "src/reservas/multas.py").resolve():
        parser.error("El borrador debe proceder de la carpeta descartable, no de la versión final")
    contenido = origen.read_bytes()
    EVIDENCIA.mkdir(parents=True, exist_ok=True)
    copia = RAIZ / "docs/lab12/borrador-e5-multas.py.txt"
    copia.write_bytes(contenido)
    print("SHA-256 del borrador:", hashlib.sha256(contenido).hexdigest(), flush=True)
    with tempfile.TemporaryDirectory(prefix="e5_borrador_", dir=RAIZ) as temporal:
        carpeta = Path(temporal)
        (carpeta / "__init__.py").touch()
        (carpeta / "multas.py").write_bytes(contenido)
        medir(f"{carpeta.name}.multas", "e5-borrador.json")
    codigo = medir("reservas.multas", "e5-final.json")
    print("Evidencia guardada; un fallo del borrador no impide medir la versión final.")
    return codigo


if __name__ == "__main__":
    sys.exit(main())
