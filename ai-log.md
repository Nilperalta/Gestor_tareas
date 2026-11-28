# Bitácora de IA

Esta bitácora registra cómo trabajaste con el agente durante el laboratorio: qué le pediste, qué propuso, qué decidiste y cómo lo comprobaste. No se evalúa cuánto código escribió la IA, sino tu criterio: por qué aceptaste, rechazaste o ajustaste cada propuesta. Agrega una entrada por cada paso del laboratorio y otra cada vez que deshagas un cambio del agente.

## Plantilla

Copia este bloque para cada entrada nueva:

```markdown
### Entrada N

- **Fecha:** AAAA-MM-DD
- **Paso del laboratorio:** (por ejemplo: memoria del proyecto, plan, RED de completar, GREEN de completar, refactor)
- **Prompt clave (literal):**
  > Pega aquí el prompt exacto que usaste.
- **Qué propuso el agente:** resumen en una o dos líneas.
- **Decisión:** aceptado / rechazado / ajustado. Por qué: ...
- **Cómo lo verifiqué:** tests (`python -m pytest`), navegador (`python servidor.py`), lectura del cambio...
```

## Ejemplo (no cuenta como entrada)

### Entrada de ejemplo

- **Fecha:** el día del laboratorio
- **Paso del laboratorio:** memoria del proyecto (`/init`)
- **Prompt clave (literal):**
  > /init
- **Qué propuso el agente:** creó `AGENTS.md` con un resumen del proyecto, cómo ejecutarlo y una descripción de los archivos.
- **Decisión:** ajustado. Quité la descripción archivo por archivo, porque el agente la puede deducir leyendo el código. Agregué lo que no puede adivinar: que `servidor.py` y `almacen.py` no se modifican, que los mensajes de error deben ser exactamente los del docstring y que nunca se cambia un test solo para que pase.
- **Cómo lo verifiqué:** leí el archivo completo antes de guardarlo y comprobé que los comandos que menciona funcionan: `python -m pytest` pasa los tests de `agregar` y `python servidor.py` abre la página.

## Entradas

### Entrada 1

- **Fecha:** 2026-11-21
- **Paso del laboratorio:** memoria del proyecto (`/init`)
- **Prompt clave (literal):**
  > Create or update `AGENTS.md` for this repository.
  >
  > The goal is a compact instruction file that helps future OpenCode sessions avoid mistakes and ramp up quickly. Every line should answer: "Would an agent likely miss this without help?" If not, leave it out.
  >
  > User-provided focus or constraints (honor these):
  >
  >
  > ## How to investigate
  >
  > Read the highest-value sources first:
  > - `README*`, root manifests, workspace config, lockfiles
  > - build, test, lint, formatter, typecheck, and codegen config
  > - CI workflows and pre-commit / task runner config
  > - existing instruction files (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/`, `.cursorrules`, `.github/copilot-instructions.md`)
  > - repo-local OpenCode config such as `opencode.json`
  >
  > If architecture is still unclear after reading config and docs, inspect a small number of representative code files to find the real entrypoints, package boundaries, and execution flow. Prefer reading the files that explain how the system is wired together over random leaf files.
  >
  > Prefer executable sources of truth over prose. If docs conflict with config or scripts, trust the executable source and only keep what you can verify.
  >
  > ## What to extract
  >
  > Look for the highest-signal facts for an agent working in this repo:
  > - exact developer commands, especially non-obvious ones
  > - how to run a single test, a single package, or a focused verification step
  > - required command order when it matters, such as `lint -> typecheck -> test`
  > - monorepo or multi-package boundaries, ownership of major directories, and the real app/library entrypoints
  > - framework or toolchain quirks: generated code, migrations, codegen, build artifacts, special env loading, dev servers, infra deploy flow
  > - testing quirks: fixtures, integration test prerequisites, snapshot workflows, required services, flaky or expensive suites
  > - important constraints from existing instruction files worth preserving
  >
  > Good `AGENTS.md` content is usually hard-earned context that took reading multiple files to infer.
  >
  > ## Questions
  >
  > Only ask the user questions if the repo cannot answer something important. Use the `question` tool for one short batch at most.
  >
  > Good questions:
  > - undocumented team conventions
  > - branch / PR / release expectations
  > - missing setup or test prerequisites that are known but not written down
  >
  > Do not ask about anything the repo already makes clear.
  >
  > ## Writing rules
  >
  > Include only high-signal, repo-specific guidance such as:
  > - exact commands and shortcuts the agent would otherwise guess wrong
  > - architecture notes that are not obvious from filenames
  > - conventions that differ from language or framework defaults
  > - setup requirements, environment quirks, and operational gotchas
  > - references to existing instruction sources that matter
  >
  > Exclude:
  > - generic software advice
  > - long tutorials or exhaustive file trees
  > - obvious language conventions
  > - speculative claims or anything you could not verify
  > - content better stored in another file referenced via `opencode.json` `instructions`
  >
  > When in doubt, omit.
  >
  > Prefer short sections and bullets. If the repo is simple, keep the file simple. If the repo is large, summarize the few structural facts that actually change how an agent should work.
  >
  > If `AGENTS.md` already exists at `C:\Users\Nilda\Downloads\gestor-tareas`, improve it in place rather than rewriting blindly. Preserve verified useful guidance, delete fluff or stale claims, and reconcile it with the current codebase.

  > crea el archivo y responde a partir de ahora siempre en español
- **Qué propuso el agente:** un `AGENTS.md` compacto con los comandos (`python -m pytest`, un test suelto y `python servidor.py`), las reglas del proyecto, el contrato de las funciones y el flujo TDD.
- **Decisión:** aceptado y ajustado. Dejé fuera la descripción archivo por archivo y los consejos genéricos, porque se deducen leyendo el código. Conservé lo que no es obvio: no tocar `servidor.py` ni `almacen.py`, solo biblioteca estándar, mensajes de error exactos, no cambiar tests para que pasen y mantener los módulos en la raíz.
- **Cómo lo verifiqué:** leí el archivo completo antes de guardarlo; comprobé que `python -m pytest` daba 8 tests en verde y que `python servidor.py` era el comando de la vista. También confirmé que la carpeta todavía no era un repositorio Git y lo inicialicé con `git init` y el commit `chore: proyecto base`.

### Entrada 2

- **Fecha:** 2026-11-21
- **Paso del laboratorio:** plan
- **Prompt clave (literal):**
  > Quiero implementar completar, eliminar y editar de tareas.py con TDD, una función a la vez. Propón un plan: para cada función, qué tests escribirías (uno por cada regla del docstring) y en qué orden. No escribas código todavía.
- **Qué propuso el agente:** trabajar en el orden `completar` → `eliminar` → `editar` + REFACTOR, con una tabla de tests por cada regla del docstring, el ciclo RED/GREEN y un commit por función. Para `editar` propuso validar el id antes que el título.
- **Decisión:** aceptado. Aprobé el orden y la validación del id primero. Rechacé escribir un test para la combinación "id inexistente + título inválido", porque el docstring no define cuál error debe ganar y no quería inventar contrato.
- **Cómo lo verifiqué:** revisé que hubiera al menos un test por regla, que el plan empezara por los tests y que no propusiera tocar `servidor.py`, `almacen.py` ni agregar dependencias.

### Entrada 3

- **Fecha:** 2026-11-21
- **Paso del laboratorio:** RED de `completar`
- **Prompt clave (literal):**
  > Sí, lo aprubo, y ya hice mi git init
- **Qué propuso el agente:** escribir solo los tests de `completar` en `test_tareas.py`: marcar y devolver la tarea, id inexistente, lista vacía y completar una tarea ya hecha.
- **Decisión:** aceptado. Los tests usan el mensaje exacto anclado (`^No existe la tarea 7$`) para que un texto extra también falle.
- **Cómo lo verifiqué:** `python -m pytest -k completar -v` dio 4 fallos, todos con `NotImplementedError`; la suite completa quedó en 4 failed y 8 passed. `git status` mostraba solo `test_tareas.py` modificado.

### Entrada 4

- **Fecha:** 2026-11-21
- **Paso del laboratorio:** GREEN de `completar`
- **Prompt clave (literal):**
  > Sí, sigue
- **Qué propuso el agente:** recorrer la lista, marcar `hecha = True` y devolver la tarea; si no encuentra el id, lanzar `ValueError(f"No existe la tarea {id_tarea}")`.
- **Decisión:** aceptado. No hizo falta tocar ningún test.
- **Cómo lo verifiqué:** `python -m pytest` pasó los 12 tests; revisé el `git diff` y guardé test y código juntos en el commit `feat: completar tareas` (`6dc69d4`).

### Entrada 5

- **Fecha:** 2026-11-21
- **Paso del laboratorio:** RED de `eliminar`
- **Prompt clave (literal):**
  > sí, sigue
- **Qué propuso el agente:** cinco tests: quitar y devolver la tarea, no renumerar las demás, id inexistente, lista vacía y borrar la primera y la última.
- **Decisión:** aceptado.
- **Cómo lo verifiqué:** `python -m pytest -k eliminar -v` dio 5 fallos con `NotImplementedError`; la suite completa quedó en 5 failed y 12 passed.

### Entrada 6

- **Fecha:** 2026-11-21
- **Paso del laboratorio:** GREEN de `eliminar`
- **Prompt clave (literal):**
  > Sigue
- **Qué propuso el agente:** buscar el índice de la tarea y devolverla con `tareas.pop(indice)`, que conserva el orden y no renumera los ids; si no existe, lanzar el mismo `ValueError`.
- **Decisión:** aceptado. No se modificaron los tests.
- **Cómo lo verifiqué:** `python -m pytest` pasó los 17 tests; revisé el `git diff` y hice el commit `feat: eliminar tareas` (`518b713`).

### Entrada 7

- **Fecha:** 2026-11-21
- **Paso del laboratorio:** RED de `editar`
- **Prompt clave (literal):**
  > sigue
- **Qué propuso el agente:** siete tests: cambiar y devolver la tarea, quitar espacios, título vacío, 80 caracteres aceptados, 81 rechazados, `hecha` intacta e id inexistente.
- **Decisión:** aceptado. Se mantuvo la decisión del plan: validar el id primero y no testear la combinación ambigua con título inválido.
- **Cómo lo verifiqué:** `python -m pytest -k editar -v` dio 7 fallos con `NotImplementedError`; la suite completa quedó en 7 failed y 17 passed.

### Entrada 8

- **Fecha:** 2026-11-21
- **Paso del laboratorio:** GREEN de `editar` + REFACTOR
- **Prompt clave (literal):**
  > sigue
- **Qué propuso el agente:** validar el id primero, aplicar las reglas del título y devolver la tarea. Después, con todo en verde, extrajo la validación a `validar_titulo` y la reutilizó en `agregar` y `editar`.
- **Decisión:** aceptado. El refactor se hizo sin cambiar ningún test, para comprobar que el comportamiento se conservaba.
- **Cómo lo verifiqué:** `python -m pytest` pasó los 24 tests antes y después del refactor; revisé el `git diff` y hice el commit `feat: editar tareas` (`a62aac3`). Queda pendiente la comprobación manual en el navegador con `python servidor.py`.

### Entrada 9

- **Fecha:** 2026-11-27
- **Paso del laboratorio:** deshacer (`/undo`) — paso 5
- **Prompt clave (literal):**
  > Traduce al inglés todos los mensajes de error de tareas.py.
  >
  > Este cambio es intencional y forma parte del paso 5 del laboratorio para practicar /undo. Solo modifica los mensajes de error de tareas.py.
  >
  > No modifiques los tests ni otros archivos. No hagas commits ni push.
- **Qué propuso el agente:** modificó las cinco líneas de los mensajes de error de `tareas.py`, sin tocar los tests ni otros archivos.
- **Decisión:** rechazado. Los mensajes de error son parte del contrato y los tests los comparan; el cambio dejó 9 tests en rojo. Lo deshice con `/undo`. Al principio `/undo` revertía también los mensajes posteriores de la conversación; comprendí que debía retroceder hasta el mensaje que originó la modificación.
- **Cómo lo verifiqué:** `git diff` mostró solo las cinco líneas modificadas y `python -m pytest` dio 9 failed y 15 passed. Tras `/undo`, comprobé en VS Code que los mensajes volvieron al español y, en Git Bash, que `git status` estaba limpio, `git diff` no mostraba cambios y `python -m pytest` daba 24 passed in 0.15s.

### Entrada 10

- **Fecha:** 2026-11-27
- **Paso del laboratorio:** verificación manual en el navegador (pasos 4 y 6)
- **Prompt clave (literal):**
  > No aplica: verificación manual, sin prompt al agente.
- **Qué propuso el agente:** nada; esta comprobación la hice yo ejecutando `python servidor.py`.
- **Decisión:** verificado. Las cinco comprobaciones funcionaron.
- **Cómo lo verifiqué:** agregar, completar, editar y eliminar tareas, y la persistencia al recargar la página, todo correcto. Esto cierra la comprobación que quedó pendiente en la entrada 8.

### Entrada 11

- **Fecha:** 2026-11-27
- **Paso del laboratorio:** observación posterior a la verificación
- **Prompt clave (literal):**
  > No aplica: observación propia.
- **Qué propuso el agente:** nada; detecté que una tarea completada se puede editar y conserva `hecha = True`.
- **Decisión:** no modificar el código. Al contrastar la observación con el docstring de `editar()` ("No cambia si la tarea está hecha o no"), confirmé que conservar el estado de completada es el comportamiento especificado por el laboratorio; cualquier cambio requeriría redefinir esa regla de negocio.
- **Cómo lo verifiqué:** lo comprobé manualmente en el navegador al editar una tarea completada y contrasté el resultado con el docstring de `editar()`.

### Entrada 12

- **Fecha:** 2026-11-27
- **Paso del laboratorio:** revisión final de la documentación (`AGENTS.md` y `README.md`)
- **Prompt clave (literal):**
  > Continuemos con la revisión final de AGENTS.md y README.md.
  >
  > El laboratorio ya está implementado, los 24 tests pasan, la práctica de /undo está completada y la verificación manual en el navegador fue satisfactoria.
  >
  > ## AGENTS.md
  >
  > - Corrige el nombre incorrecto del test individual identificado en el diagnóstico anterior.
  > - Actualiza la instrucción obsoleta sobre extraer la validación de títulos, porque validar_titulo() ya existe.
  > - Actualiza las instrucciones relacionadas con las funciones que ya fueron implementadas.
  > - Conserva la metodología TDD para futuros cambios.
  > - Mantén el archivo compacto, específico y sin información redundante.
  >
  > Comprueba que conserva las cinco reglas exigidas por el laboratorio:
  >
  > 1. Comandos python -m pytest y python servidor.py.
  > 2. No modificar servidor.py ni almacen.py.
  > 3. No agregar dependencias nuevas.
  > 4. Respetar los mensajes de error exactos de los docstrings.
  > 5. Nunca modificar un test únicamente para que pase.
  >
  > ## README.md
  >
  > Conserva el enunciado original del laboratorio y sus instrucciones.
  >
  > Propón una sección claramente diferenciada con:
  >
  > - Descripción del proyecto.
  > - Funcionalidades implementadas.
  > - Requisitos y comandos de ejecución.
  > - Resultado de las pruebas automatizadas.
  > - Metodología TDD aplicada.
  > - Declaración transparente del uso de OpenCode y de mi participación en la planificación, revisión y verificación.
  > - Posibles mejoras futuras, incluyendo la observación sobre la edición de tareas completadas.
  >
  > Evita duplicar innecesariamente el contenido de ai-log.md.
  >
  > ## Restricciones
  >
  > - No inventes información.
  > - No modifiques archivos de código ni tests.
  > - Conserva los cambios pendientes de ai-log.md.
  > - No hagas commits ni push.
  > - Presenta el contenido propuesto de ambos documentos y justifica los cambios.
  >
  > Por ahora, únicamente presenta el plan. Espera mi aprobación antes de editar los archivos.
- **Qué propuso el agente:** corregir en `AGENTS.md` el test individual, la nota sobre `validar_titulo()` y las instrucciones de las funciones ya implementadas, manteniendo el TDD; y añadir al `README.md` un "Resumen de la entrega" sin alterar el enunciado original.
- **Decisión:** aceptado con correcciones. Pedí agregar a `AGENTS.md` una sección "Control de cambios" (plan, aprobación, `git diff` y pruebas, y no hacer commits ni push sin autorización) y ajustar la regla de los tests para consultar al usuario ante una ambigüedad. En el `README.md` pedí precisar que conservar `hecha` al editar es el comportamiento especificado por el docstring de `editar()`.
- **Cómo lo verifiqué:** comprobé que `AGENTS.md` conservara las cinco reglas del laboratorio y que el `README.md` mantuviera intacto el enunciado; ejecuté `python -m pytest` (24 passed in 0.04s) y revisé `git status`, `git diff --stat` y `git diff`.

## Estado final

- Las actividades prácticas del laboratorio están completadas.
- Los documentos (`AGENTS.md`, `README.md` y `ai-log.md`) han sido revisados.
- Los 24 tests pasan (`python -m pytest`).
- La comprobación en el navegador que quedó pendiente en la entrada 8 se completó en la entrada 10.
- Queda pendiente guardar los cambios finales mediante un commit y publicar el repositorio en GitHub.
