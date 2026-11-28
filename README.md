# Laboratorio S3: gestor de tareas con un agente

**Enlaces rápidos:** [Resumen de la entrega](#resumen-de-la-entrega) · [Bitácora de IA](ai-log.md)

Vas a completar un gestor de tareas con OpenCode siguiendo el flujo de un equipo profesional: memoria del proyecto, plan, test primero, implementación, verificación y commit.
Trabajo individual. Lo que se evalúa no es cuánto código escribe el agente, sino cómo lo diriges y cómo compruebas lo que hace.

## Requisitos

- Python 3.10 o superior, con pytest:

  ```
  python -m pip install pytest
  ```

- Git con tu identidad configurada:

  ```
  git config --global user.name "Tu Nombre"
  git config --global user.email "tu@correo.com"
  ```

- OpenCode instalado y conectado a un modelo.

## Los archivos

| Archivo | Qué es |
|---|---|
| `tareas.py` | Las funciones del gestor. `agregar` ya funciona; `completar`, `eliminar` y `editar` están por implementar. Las reglas de cada una están en su docstring. **Aquí trabajas.** |
| `test_tareas.py` | Los tests de `agregar`, que sirven de modelo. **Tus tests van aquí.** |
| `servidor.py` | La vista web local que muestra las tareas en el navegador. No lo modifiques. |
| `almacen.py` | Guarda las tareas en `tareas.json`. No lo modifiques. |
| `ai-log.md` | Tu bitácora de IA: una plantilla y un ejemplo. |
| `.gitignore` | Lo que Git no debe guardar: `tareas.json` y las cachés de Python y pytest. |

## Paso 0: mira la app

```
python -m pytest
```

Los 8 tests de `agregar` pasan. Ahora, en una segunda terminal:

```
python servidor.py
```

Se abre http://127.0.0.1:8000 con tres tareas de ejemplo. Agrega una tarea: funciona. Pulsa **Completar**: aparece un aviso amarillo que dice `completar() aún no está implementada`.

Deja el servidor encendido. Cuando cambies `tareas.py`, basta con recargar la página (F5) para ver el cambio. Si el archivo tiene un error mientras el agente lo edita, la página lo muestra en rojo; no hace falta reiniciar el servidor.

## Paso 1: Git y memoria del proyecto

Primero convierte la carpeta en un repositorio de Git. ¿Por qué antes de abrir el agente? Porque `/undo` de OpenCode restaura los archivos solo dentro de un repositorio de Git.

```
git init
git add .
git commit -m "chore: proyecto base"
```

Abre OpenCode en la carpeta del proyecto:

```
opencode
```

Ejecuta `/init`. El agente lee el proyecto y crea (o actualiza) `AGENTS.md`, la memoria del proyecto. No lo aceptes tal cual: revísalo y corrígelo. Debe:

- [ ] incluir los comandos `python -m pytest` y `python servidor.py`;
- [ ] decir que no se tocan `servidor.py` ni `almacen.py`;
- [ ] prohibir dependencias nuevas;
- [ ] pedir los mensajes de error exactos de los docstrings;
- [ ] prohibir cambiar un test solo para que pase.

Y borra lo que el agente puede deducir leyendo el código: la descripción archivo por archivo y los consejos genéricos.

Guarda la versión revisada y anota en `ai-log.md` qué cambiaste y por qué (la bitácora trae un ejemplo de esta entrada):

```
git add AGENTS.md
git commit -m "docs: AGENTS.md revisado"
```

## Paso 2: plan

Pulsa Shift+Tab para cambiar al agente **Plan** y pide un plan, sin código:

> Quiero implementar `completar`, `eliminar` y `editar` de `tareas.py` con TDD, una función a la vez. Propón un plan: para cada función, qué tests escribirías (uno por cada regla del docstring) y en qué orden. No escribas código todavía.

Critica el plan antes de aceptarlo:

- ¿Cubre cada regla del docstring?
- ¿Empieza por los tests?
- ¿Propone tocar `servidor.py` o agregar dependencias?

Ajústalo con otro prompt si hace falta y anota en `ai-log.md` qué aceptaste, qué rechazaste y por qué.

## Paso 3: RED

Cambia al agente **Build** (Shift+Tab) y pide solo los tests de `completar`, sin implementar la función. También puedes escribirlos tú.

> Escribe en `test_tareas.py` los tests de `completar`, uno por cada regla de su docstring, con el mismo estilo que los tests de `agregar`. No modifiques `tareas.py`.

Ejecútalos sin salir de OpenCode. Si escribes `!` como primer carácter del prompt, lo que sigue se ejecuta como comando de terminal:

```
!python -m pytest
```

Los tests nuevos deben fallar con `NotImplementedError`: eso es RED. Si alguno pasa con la función todavía sin implementar, ese test no prueba lo que crees.

## Paso 4: GREEN

> Implementa `completar` en `tareas.py` para que pasen los tests. No modifiques los tests.

Verifica tú mismo:

- `!python -m pytest` está todo en verde;
- recarga la página y pulsa **Completar**: la tarea aparece tachada en verde.

Revisa el cambio con `git diff` y guarda el test y el código juntos:

```
git add tareas.py test_tareas.py
git commit -m "feat: completar tareas"
```

## Paso 5: deshacer

Pide a propósito un cambio que no quieres:

> Traduce al inglés todos los mensajes de error de tareas.py

Míralo con `git diff` (los mensajes son parte del contrato: los tests los comparan). Deshazlo con `/undo` (o Ctrl+X y luego U) y confirma con `git status` que `tareas.py` ya no aparece como modificado.

Ten en cuenta dos límites: `/undo` no revierte lo que hayan hecho los comandos de terminal, y fuera de un repositorio de Git solo retrocede la conversación. Anota este paso en `ai-log.md`.

## Paso 6: repite

Haz `eliminar` y luego `editar` con el mismo ciclo: tests que fallan, implementación, verificación y un commit por función.

En `editar` aparece el paso REFACTOR: `editar` necesita las mismas reglas de título que `agregar`. Con los tests en verde, pide extraer la validación del título a una sola función que usen las dos, y comprueba que todos los tests sigan en verde antes del commit.

## Comandos útiles de OpenCode

| Comando | Para qué sirve |
|---|---|
| Shift+Tab | Cambiar entre los agentes Plan y Build |
| `@archivo` | Adjuntar un archivo al prompt, por ejemplo `@tareas.py` |
| `!comando` | Ejecutar un comando en la terminal, por ejemplo `!python -m pytest` |
| `/init` | Crear o actualizar `AGENTS.md` |
| `/undo` y `/redo` | Deshacer o rehacer el último cambio (Ctrl+X U / Ctrl+X R) |
| `/compact` | Resumir la sesión cuando se hace larga |

## Restricciones

- No modifiques `servidor.py` ni `almacen.py`.
- Solo la biblioteca estándar de Python (pytest solo para los tests).
- Los mensajes de error deben ser exactamente los de los docstrings.
- Nunca cambies un test para que pase.

## Entregable

Tu repositorio con:

- `AGENTS.md` revisado por ti;
- todos los tests en verde (`python -m pytest`);
- al menos 3 commits (compruébalo con `git log --oneline`);
- `ai-log.md` con los prompts clave, los planes que aceptaste o rechazaste y por qué.

## Problemas frecuentes

| Problema | Solución |
|---|---|
| El puerto 8000 está ocupado | `python servidor.py 8001` y abre http://127.0.0.1:8001 |
| `git commit` pide tu identidad | Ejecuta los dos comandos `git config --global` de los requisitos |
| `No module named pytest` | `python -m pip install pytest` |
| El navegador no se abre | Abre http://127.0.0.1:8000 a mano |
| `/undo` no restauró los archivos | Revisa que ejecutaste `git init` y el primer commit |

---

## Resumen de la entrega

> El enunciado original de arriba se conserva sin cambios. El detalle de los
> prompts y decisiones está en `ai-log.md`.

### Descripción del proyecto

Gestor de tareas en Python con una vista web local. Cada tarea es un
diccionario `{"id", "titulo", "hecha"}`. Las funciones de `tareas.py` reciben
la lista, la modifican en el lugar y devuelven la tarea afectada. La vista web
(`servidor.py`) y la persistencia en `tareas.json` (`almacen.py`) ya venían
provistas por el laboratorio.

### Funcionalidades implementadas

- `agregar`: crea una tarea al final con el id más alto + 1 y `hecha = False`.
- `completar`: marca una tarea como hecha; repetirlo no es error.
- `eliminar`: quita la tarea sin renumerar las demás.
- `editar`: cambia el título conservando el estado `hecha`.
- `validar_titulo()`: validación común de títulos; recorta espacios y aplica
  el límite de 80 caracteres con los mensajes exactos del contrato.
- Error de id inexistente con el mensaje `No existe la tarea <id>`.

### Requisitos y ejecución

- Python 3.10 o superior.
- pytest, solo para los tests: `python -m pip install pytest`.
- Tests: `python -m pytest`.
- Vista web: `python servidor.py` → http://127.0.0.1:8000
  (o `python servidor.py 8001` si el puerto está ocupado).
- Solo biblioteca estándar; sin dependencias de producción.

### Resultado de las pruebas

`python -m pytest` → **24 tests en verde**: 8 de `agregar`, 4 de `completar`,
5 de `eliminar` y 7 de `editar`. Hay al menos un test por cada regla de los
docstrings.

### Metodología TDD aplicada

El trabajo se hizo en ciclos RED → GREEN → REFACTOR, una función a la vez:
primero los tests que fallaban con `NotImplementedError`, después la
implementación, la suite completa en verde y un commit por función. En
`editar` se extrajo la validación de títulos a `validar_titulo()` y se
comprobó que los 24 tests siguieran pasando.

### Uso de OpenCode y participación

Usé OpenCode como agente de programación. También usé ChatGPT como apoyo
para revisar el laboratorio, preparar los prompts, analizar las propuestas de
OpenCode y revisar la documentación final. Mi participación fue definir el
alcance y las restricciones, pedir y criticar el plan, aprobar el orden de
trabajo, revisar los cambios con `git diff`, ejecutar y verificar los tests,
comprobar la aplicación en el navegador, practicar `/undo` y decidir qué
cambios aceptar o rechazar. El agente propuso el plan y escribió los tests y
las implementaciones bajo esas indicaciones. Los prompts y las decisiones
están registrados en `ai-log.md`.

### Posibles mejoras futuras

- Editar una tarea completada y conservar su estado es el comportamiento
  establecido actualmente por el docstring de `editar()` ("No cambia si la
  tarea está hecha o no"). Permitir otra conducta requeriría redefinir esa
  regla de negocio.
- Definir el contrato cuando el id no existe y el título es inválido. Hoy se
  valida primero el id; si se decide otro orden, conviene agregar el test
  correspondiente.
