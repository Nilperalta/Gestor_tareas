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

## Ejemplo

### Entrada 1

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
