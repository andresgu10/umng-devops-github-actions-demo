"""Restaura el comportamiento correcto para el segundo commit."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "src" / "calculadora.py"
s = p.read_text(encoding="utf-8")
good = "def sumar(a: float, b: float) -> float:\n    return a + b"
bad = "def sumar(a: float, b: float) -> float:\n    return a - b"
if bad in s:
    p.write_text(s.replace(bad, good, 1), encoding="utf-8")
    print("Función sumar corregida")
elif good in s:
    print("La función ya está correcta")
else:
    raise SystemExit("No se pudo localizar la función sumar; verificar el archivo")
