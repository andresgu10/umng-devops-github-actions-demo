# Preparación rápida del proyecto UMNG

Este es el proyecto real utilizado por la demostración de la presentación de Ingeniería de Software II.

## Ejecución local

```bash
python -m unittest discover -s tests -v
python scripts/build_artifact.py
python scripts/ensayo_local.py
```

El ensayo reproduce: 8 tests en verde → error intencional → 3 tests fallan → corrección → 8 tests en verde; termina con la calculadora correcta. Lo anterior es evidencia local y NO sustituye la evidencia remota de GitHub Actions.

## Estructura de la demo remota

1. Crear un repositorio nuevo y enviar el proyecto correcto a `main`.
2. Observar en Actions la ejecución exitosa y el artefacto `calculadora-demo`.
3. Crear rama `feature/demo-error-suma`, correr `scripts/inyectar_fallo.py`, confirmar 3 pruebas fallidas, push y abrir PR hacia `main`.
4. Verificar la ejecución remota en rojo y conservar URL/captura.
5. Ejecutar `scripts/corregir_fallo.py`, comprobar 8 tests, commit y push a la misma rama/PR.
6. Verificar los checks remotos en verde y el artefacto en la ejecución exitosa.
7. Configurar y comprobar protección de `main` si el plan y los permisos permiten.
8. Solo fusionar el PR cuando estén aprobadas las validaciones y documentadas las evidencias.

No subir credenciales ni confundir prueba local con ejecución remota. GitHub Actions integra y prueba; este ejemplo NO despliega a nube ni a producción.
