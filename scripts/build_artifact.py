"""Crea un artefacto reproducible para entregar; no despliega a producción."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
out = root / "dist" / "calculadora_demo.zip"
out.parent.mkdir(exist_ok=True)
with ZipFile(out, "w", compression=ZIP_DEFLATED) as archive:
    for name in ["README.md", "src/__init__.py", "src/calculadora.py"]:
        archive.write(root / name, arcname=name)
print(f"Artefacto creado: {out}")
