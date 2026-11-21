"""Tests de tareas.py. Ejecútalos con: python -m pytest

Estos tests de agregar() son el modelo: un test por cada regla del docstring.
Escribe los de completar(), eliminar() y editar() con el mismo estilo,
antes de implementar cada función.
"""

import pytest

from tareas import agregar, completar, editar, eliminar


def test_agregar_devuelve_la_tarea_y_la_pone_al_final():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    tarea = agregar(tareas, "Leer")
    assert tarea == {"id": 2, "titulo": "Leer", "hecha": False}
    assert tareas[-1] == tarea
    assert len(tareas) == 2


def test_agregar_quita_los_espacios_de_los_extremos():
    tareas = []
    tarea = agregar(tareas, "   Estudiar para el parcial  ")
    assert tarea["titulo"] == "Estudiar para el parcial"


def test_agregar_titulo_vacio_da_error():
    tareas = []
    with pytest.raises(ValueError, match="El título no puede estar vacío"):
        agregar(tareas, "    ")
    assert tareas == []


def test_agregar_acepta_un_titulo_de_80_caracteres():
    tareas = []
    tarea = agregar(tareas, "a" * 80)
    assert tarea["titulo"] == "a" * 80


def test_agregar_titulo_de_81_caracteres_da_error():
    tareas = []
    with pytest.raises(ValueError, match="El título no puede superar 80 caracteres"):
        agregar(tareas, "a" * 81)
    assert tareas == []


def test_agregar_en_lista_vacia_usa_el_id_1():
    tareas = []
    tarea = agregar(tareas, "Estudiar")
    assert tarea["id"] == 1


def test_agregar_usa_el_id_mas_alto_mas_uno():
    # Las tareas 2, 3 y 4 se eliminaron: el id nuevo no debe repetir ninguno.
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 5, "titulo": "Leer", "hecha": False},
    ]
    tarea = agregar(tareas, "Practicar")
    assert tarea["id"] == 6


def test_agregar_la_tarea_nueva_empieza_sin_hacer():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": True}]
    tarea = agregar(tareas, "Leer")
    assert tarea["hecha"] is False


def test_completar_marca_la_tarea_y_la_devuelve():
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 2, "titulo": "Leer", "hecha": False},
    ]
    tarea = completar(tareas, 2)
    assert tarea == {"id": 2, "titulo": "Leer", "hecha": True}
    assert tareas[1] == tarea
    assert len(tareas) == 2
    assert tareas[0] == {"id": 1, "titulo": "Estudiar", "hecha": False}


def test_completar_id_inexistente_da_error():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    with pytest.raises(ValueError, match="^No existe la tarea 7$"):
        completar(tareas, 7)
    assert tareas == [{"id": 1, "titulo": "Estudiar", "hecha": False}]


def test_completar_en_lista_vacia_da_error():
    tareas = []
    with pytest.raises(ValueError, match="^No existe la tarea 7$"):
        completar(tareas, 7)
    assert tareas == []


def test_completar_una_tarea_ya_hecha_no_da_error():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": True}]
    tarea = completar(tareas, 1)
    assert tarea == {"id": 1, "titulo": "Estudiar", "hecha": True}
    assert len(tareas) == 1
    assert tareas[0]["hecha"] is True


def test_eliminar_quita_la_tarea_y_la_devuelve():
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 2, "titulo": "Leer", "hecha": True},
    ]
    tarea = eliminar(tareas, 2)
    assert tarea == {"id": 2, "titulo": "Leer", "hecha": True}
    assert tareas == [{"id": 1, "titulo": "Estudiar", "hecha": False}]


def test_eliminar_no_renumera_las_demas():
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 2, "titulo": "Leer", "hecha": False},
        {"id": 3, "titulo": "Practicar", "hecha": False},
    ]
    eliminar(tareas, 2)
    assert [tarea["id"] for tarea in tareas] == [1, 3]


def test_eliminar_id_inexistente_da_error():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    with pytest.raises(ValueError, match="^No existe la tarea 7$"):
        eliminar(tareas, 7)
    assert tareas == [{"id": 1, "titulo": "Estudiar", "hecha": False}]


def test_eliminar_en_lista_vacia_da_error():
    tareas = []
    with pytest.raises(ValueError, match="^No existe la tarea 7$"):
        eliminar(tareas, 7)
    assert tareas == []


def test_eliminar_la_primera_y_la_ultima():
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 2, "titulo": "Leer", "hecha": False},
        {"id": 3, "titulo": "Practicar", "hecha": False},
    ]
    primera = eliminar(tareas, 1)
    ultima = eliminar(tareas, 3)
    assert primera["id"] == 1
    assert ultima["id"] == 3
    assert [tarea["id"] for tarea in tareas] == [2]


def test_editar_cambia_el_titulo_y_devuelve_la_tarea():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    tarea = editar(tareas, 1, "Leer")
    assert tarea == {"id": 1, "titulo": "Leer", "hecha": False}
    assert tareas == [tarea]


def test_editar_quita_los_espacios_de_los_extremos():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    tarea = editar(tareas, 1, "   Leer el README   ")
    assert tarea["titulo"] == "Leer el README"


def test_editar_titulo_vacio_da_error():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    with pytest.raises(ValueError, match="^El título no puede estar vacío$"):
        editar(tareas, 1, "   ")
    assert tareas == [{"id": 1, "titulo": "Estudiar", "hecha": False}]


def test_editar_acepta_un_titulo_de_80_caracteres():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    tarea = editar(tareas, 1, "a" * 80)
    assert tarea["titulo"] == "a" * 80


def test_editar_titulo_de_81_caracteres_da_error():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    with pytest.raises(ValueError, match="^El título no puede superar 80 caracteres$"):
        editar(tareas, 1, "a" * 81)
    assert tareas == [{"id": 1, "titulo": "Estudiar", "hecha": False}]


def test_editar_no_cambia_si_esta_hecha():
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": True},
        {"id": 2, "titulo": "Leer", "hecha": False},
    ]
    editar(tareas, 1, "Estudiar más")
    editar(tareas, 2, "Leer más")
    assert tareas[0] == {"id": 1, "titulo": "Estudiar más", "hecha": True}
    assert tareas[1] == {"id": 2, "titulo": "Leer más", "hecha": False}


def test_editar_id_inexistente_da_error():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    with pytest.raises(ValueError, match="^No existe la tarea 7$"):
        editar(tareas, 7, "Leer")
    assert tareas == [{"id": 1, "titulo": "Estudiar", "hecha": False}]
