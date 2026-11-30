# Calculadora + GitHub Actions | Demostración académica

Ejemplo de **integración continua (CI)** sin servicios cloud de despliegue y sin librerías externas.

## Ejecutar en local

```bash
python -m unittest discover -s tests -v
python scripts/build_artifact.py
```

## Estructura

- `src/calculadora.py`: código de la calculadora.
- `tests/test_calculadora.py`: 8 pruebas unitarias.
- `.github/workflows/ci.yml`: automatiza sintaxis, test y paquete ZIP.
- `scripts/inyectar_fallo.py`: introduce un bug demostrativo.
- `scripts/corregir_fallo.py`: lo revierte.
- `dist/calculadora_demo.zip`: generado por el pipeline (no se versiona).

**El workflow CI no despliega a producción.** Produce un artefacto descargable; eso se parece a la preparación de *continuous delivery*, pero no equivale a *continuous deployment*.

## Seguridad y calidad

- `permissions: contents: read` aplica privilegio mínimo.
- Pruebas por PR y cada push a main; se recomienda exigir checks mediante protección de ramas cuando el plan/repositorio lo permitan.
- En un equipo real, revisar acciones de terceros, considerar pinning por SHA y habilitar secret scanning.

## Demo

Consultar `GUIA_DEMO.md` (resumen de 15 minutos). La guía completa de exposición (guion de 34 diapositivas) se distribuye por separado y no forma parte del repositorio.

Para verificar todo el ciclo sin conexión, ejecutar `python scripts/ensayo_local.py`.

Fuentes: https://docs.github.com/en/actions/get-started/continuous-integration ; https://docs.github.com/en/actions/tutorials/build-and-test-code/python
