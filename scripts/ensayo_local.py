"""Ensayo local CI: prueba correcta -> fallo intencional -> corrección -> artefacto.

No requiere GitHub ni dependencias externas. Deja src/calculadora.py corregido.
"""
from pathlib import Path
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SUMA_CORRECTA = "def sumar(a: float, b: float) -> float:\n    return a + b"
SUMA_DEFECTUOSA = "def sumar(a: float, b: float) -> float:\n    return a - b"
# Sin bytecode en caché: inyectar y corregir ocurren en el mismo segundo y el
# archivo conserva su tamaño, así que Python reutilizaría un .pyc obsoleto.
ENTORNO = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}


def ejecutar(nombre, comando, esperado):
    print(f"\n--- {nombre} ---", flush=True)
    resultado = subprocess.run([sys.executable, *comando], cwd=ROOT, env=ENTORNO)
    print(f"Código de salida: {resultado.returncode} (esperado: {esperado})", flush=True)
    if resultado.returncode != esperado:
        raise RuntimeError(f"Resultado inesperado en {nombre}")


def main():
    archivo = ROOT / "src" / "calculadora.py"
    for cache in (ROOT / "src" / "__pycache__", ROOT / "tests" / "__pycache__"):
        shutil.rmtree(cache, ignore_errors=True)
    try:
        # Normalizar estado para repetir el ensayo con seguridad.
        ejecutar("Estado correcto inicial", ["scripts/corregir_fallo.py"], 0)
        ejecutar("Ocho pruebas correctas", ["-m", "unittest", "discover", "-s", "tests", "-v"], 0)
        ejecutar("Introducir regresión", ["scripts/inyectar_fallo.py"], 0)
        ejecutar("Detectar regresión (fallo esperado)", ["-m", "unittest", "discover", "-s", "tests", "-v"], 1)
        ejecutar("Corregir regresión", ["scripts/corregir_fallo.py"], 0)
        ejecutar("Ocho pruebas correctas nuevamente", ["-m", "unittest", "discover", "-s", "tests", "-v"], 0)
        ejecutar("Empaquetar artefacto ZIP", ["scripts/build_artifact.py"], 0)
        print("\nENSAYO CORRECTO: 8 pasan -> 3 fallan por error intencional -> 8 pasan; ZIP creado.")
    finally:
        # Nunca dejar la función sumar en estado defectuoso por la demostración.
        texto = archivo.read_text(encoding="utf-8")
        if SUMA_DEFECTUOSA in texto:
            archivo.write_text(texto.replace(SUMA_DEFECTUOSA, SUMA_CORRECTA, 1), encoding="utf-8")

if __name__ == "__main__":
    main()
