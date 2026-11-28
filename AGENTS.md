# AGENTS.md

Laboratorio de un gestor de tareas en Python. `README.md` es la guía del
ejercicio; este archivo solo recoge lo que no se deduce leyendo el código.

## Comandos

- Todos los tests: `python -m pytest`
- Un solo test: `python -m pytest test_tareas.py::test_completar_marca_la_tarea_y_la_devuelve`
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
- Nunca cambies un test únicamente para que pase. Si falla, corrige la
  implementación o consulta al usuario si existe una ambigüedad en la
  especificación.
- No edites `tareas.json`: son datos generados y está en `.gitignore`.
- Mantén los módulos en la raíz: los tests hacen `from tareas import ...`
  (no hay paquete, `src/` ni `conftest.py`).

## Contrato de las funciones

- `agregar`, `completar`, `eliminar` y `editar` ya están implementadas y
  cubiertas por tests; conserva su comportamiento.
- Cada función recibe la lista, la modifica en el lugar y devuelve el
  diccionario de la tarea afectada.
- Los docstrings de `tareas.py` son la especificación: implementa solo las
  reglas que enumeran, sin agregar validaciones propias.
- `agregar` usa el id más alto + 1; `eliminar` no renumera los ids restantes.
- La validación de títulos vive en `validar_titulo()`: quita los espacios y
  lanza los `ValueError` correspondientes. Reutilízala en cualquier función
  que reciba un título.

## Flujo de trabajo (TDD)

1. Escribe en `test_tareas.py` un test por cada regla nueva, con el estilo
   de los tests existentes.
2. Ejecuta `python -m pytest` y confirma que el test nuevo falla por la razón
   esperada (RED).
3. Implementa el cambio en `tareas.py`.
4. Verifica en verde y, si aplica, recarga la página: el servidor vuelve a
   importar `tareas.py` en cada petición, no hace falta reiniciarlo.
5. Un commit por cambio, con el test y el código juntos.

Aplica el ciclo a cada cambio; no escribas los tests después del código.

## Control de cambios

- Presenta un plan antes de modificar archivos.
- Espera la aprobación del usuario antes de implementar.
- Muestra el `git diff` y los resultados de las pruebas al finalizar.
- No hagas commits ni push sin autorización del usuario.
