# Evidencia del ensayo local (no es una ejecución de GitHub)

Se ejecutó desde la carpeta raíz: `python scripts/ensayo_local.py`.

| Fase | Comando | Resultado observado |
|---|---|---|
| Antes del error | `python -m unittest discover -s tests -v` | 8 pruebas, `OK`, código 0 |
| Error intencional | `python scripts/inyectar_fallo.py` | `sumar` modifica `a + b` por `a - b` |
| Detección | `python -m unittest discover -s tests -v` | 8 pruebas, 3 fallidas, código 1 |
| Corrección | `python scripts/corregir_fallo.py` | `sumar` vuelve a `a + b` |
| Nueva validación | `python -m unittest discover -s tests -v` | 8 pruebas, `OK`, código 0 |
| Empaquetado | `python scripts/build_artifact.py` | `dist/calculadora_demo.zip` creado |

El ensayo corresponde a un entorno local Python; no incluye mediciones de confiabilidad en producción ni evidencia de una ejecución en GitHub Actions. La herramienta de ensayo no instala ni utiliza paquetes externos.
