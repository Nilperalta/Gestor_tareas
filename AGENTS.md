# AGENTS.md

Laboratorio de un gestor de tareas en Python. `README.md` es la guía del
ejercicio; este archivo solo recoge lo que no se deduce leyendo el código.

## Comandos

- Todos los tests: `python -m pytest`
- Un solo test: `python -m pytest test_tareas.py::test_completar_marca_la_tarea`
- Vista web: `python servidor.py` (http://127.0.0.1:8000; si el puerto está
  ocupado, `python servidor.py 8001`)
- Si falta pytest: `python -m pip install pytest`

No hay build, lint, typecheck ni formateador: no los inventes.

## Reglas del proyecto

- Solo se implementa en `tareas.py` y se testea en `test_tareas.py`.
  No modifiques `servidor.py` ni `almacen.py`.
- Solo biblioteca estándar de Python (pytest únicamente para los tests).
  No agregues dependencias.
- Los mensajes de `ValueError` deben ser exactamente los de los docstrings,
  con tildes incluidas: los tests los comparan.
- Nunca cambies un test para que pase. Si falla, arregla `tareas.py`.
- No edites `tareas.json`: son datos generados y está en `.gitignore`.
- Mantén los módulos en la raíz: los tests hacen `from tareas import ...`
  (no hay paquete, `src/` ni `conftest.py`).

## Contrato de las funciones

- Cada función recibe la lista, la modifica en el lugar y devuelve el
  diccionario de la tarea afectada.
- Los docstrings de `tareas.py` son la especificación: implementa solo las
  reglas que enumeran, sin agregar validaciones propias.
- `agregar` usa el id más alto + 1; `eliminar` no renumera los ids restantes.
- `editar` comparte las reglas de título con `agregar`: cuando ambas estén en
  verde, extrae esa validación a una función común (paso REFACTOR) y vuelve a
  correr los tests.

## Flujo de trabajo (TDD, una función a la vez)

1. Escribe en `test_tareas.py` un test por cada regla del docstring, con el
   estilo de los tests de `agregar`.
2. Ejecuta `python -m pytest` y confirma que los nuevos fallan con
   `NotImplementedError` (RED).
3. Implementa la función en `tareas.py`.
4. Verifica en verde y, si aplica, recarga la página: el servidor vuelve a
   importar `tareas.py` en cada petición, no hace falta reiniciarlo.
5. Un commit por función, con el test y el código juntos.

No implementes las tres funciones de golpe ni escribas los tests después del
código.
