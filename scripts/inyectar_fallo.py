"""Introduce un error deliberado para que el CI falle en la demostración."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / "src" / "calculadora.py"
s = p.read_text(encoding="utf-8")
good = "def sumar(a: float, b: float) -> float:\n    return a + b"
bad = "def sumar(a: float, b: float) -> float:\n    return a - b"
if good in s:
    p.write_text(s.replace(good, bad, 1), encoding="utf-8")
    print("Fallo intencional introducido: sumar ahora resta")
elif bad in s:
    print("El fallo ya estaba introducido")
else:
    raise SystemExit("No se pudo localizar la función sumar; verificar el archivo")
