# Guía para una demostración de 12–15 minutos

## Antes de la clase
1. Crear un repositorio vacío en GitHub con nombre `demo-devops-actions` (preferiblemente público para evitar restricciones de plan).
2. Subir estos archivos con GitHub Desktop / VS Code o con Git CLI.
3. Comprobar `Actions` → `CI - Pruebas y artefacto`: debe salir verde después del primer push.
4. Mostrar `Actions` → ejecución → `Artifacts` → `calculadora-demo`.
5. Dejar abierto el repositorio, pantalla de `Actions` y el VS Code con el proyecto.

## Guion en vivo (12–15 min)

**0–2 min: situación inicial.** Enseñar `src`, `tests` y `.github/workflows/ci.yml`. Ejecutar `python -m unittest discover -s tests -v` (8 pruebas pasan).

**2–4 min: crear rama.** `git switch -c feature/cambio-calculadora` (o `git checkout -b ...`).

**4–6 min: introducir bug.** Ejecutar `python scripts/inyectar_fallo.py` y luego `python -m unittest discover -s tests -v`: fallarán las pruebas relacionadas con suma.

**6–8 min: subir y abrir PR.** `git add . && git commit -m "demo: introducir regresion" && git push -u origin feature/cambio-calculadora`. En GitHub abrir Pull request hacia `main` y mostrar el check fallido en `Actions` / PR.

**8–11 min: corregir.** `python scripts/corregir_fallo.py`; ejecutar de nuevo pruebas; commit y push: `git add . && git commit -m "fix: corregir suma" && git push`. El mismo PR recibirá una nueva ejecución.

**11–13 min: validar.** Mostrar los checks verdes y el artefacto en la ejecución correcta.

**13–15 min: decisión de merge.** Explicar revisión de código, permisos, checks obligatorios, y fusionar sólo si la política de rama lo permite; mostrar un ejemplo de `README` con instrucciones.

## Plan B si GitHub tarda o falla la conexión
Demostrar localmente la secuencia (tests pasan → inyectar fallo → tests fallan → corregir → tests pasan → crear artefacto). Abrir el workflow en VS Code para explicar dónde se ejecutarían los mismos comandos. No afirmar que el pipeline remoto corrió si no lo hizo.

## Preguntas habituales
- **¿Es CI o CD?** El ejemplo implementa CI y genera un artefacto; no despliega.
- **¿Por qué pasar checks no garantiza cero fallos?** Cobertura incompleta, casos no previstos, fallos de ambiente y dependencia humana.
- **¿La rama queda protegida sola?** No; protección y reviews se configuran adicionalmente.
- **¿Un PR siempre dispara Actions?** Sí cuando el workflow definido está habilitado y el evento/marca de rama corresponde; pueden aplicar controles de permisos/aprobación en forks.
