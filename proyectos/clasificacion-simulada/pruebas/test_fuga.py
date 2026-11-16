"""Auditoría de fuga temporal: las features no cambian si el futuro desaparece.

    python -m pytest pruebas -q

Codex lo pidió así: no basta con que el código "parezca" secuencial; se comprueba
recalculando con el dataset truncado en varios cortes.
"""

import importlib.util
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ESPEC = importlib.util.spec_from_file_location("modelos_clasificacion", RAIZ / "modelos.py")
M = importlib.util.module_from_spec(ESPEC)
ESPEC.loader.exec_module(M)


def partido(jornada, fecha, local, visitante, gl, gv):
    return {"temporada": "2024-25", "grupo": "1", "jornada": jornada, "partido": str(jornada),
            "fecha": fecha, "local_id": local, "visitante_id": visitante,
            "gl": gl, "gv": gv, "resultado": 0 if gl > gv else (1 if gl == gv else 2)}


def features(filas):
    elo = M.elo_partidos(filas)
    forma, dif = M.forma(filas)
    descanso = M.descanso(filas)
    return list(zip(elo, forma, dif, descanso))


def test_las_features_no_miran_el_futuro():
    filas = [
        partido(1, "2024-09-01", "A", "B", 2, 1),
        partido(1, "2024-09-01", "C", "D", 0, 0),
        partido(2, "2024-09-08", "B", "C", 1, 3),
        partido(2, "2024-09-08", "D", "A", 2, 2),
        partido(3, "2024-09-15", "A", "C", 1, 0),
        partido(3, "2024-09-15", "B", "D", 0, 2),
    ]
    completas = features(filas)
    for corte in (2, 3, 4, 5):
        truncadas = features(filas[:corte])
        assert truncadas == completas[:corte], f"fuga temporal en el corte {corte}"


def test_elo_se_actualiza_despues_del_partido():
    filas = [partido(1, "2024-09-01", "A", "B", 5, 0),
             partido(2, "2024-09-08", "A", "B", 0, 0)]
    elos = M.elo_partidos(filas)
    assert elos[0] == 60.0          # nadie tiene Elo previo: solo la ventaja de casa
    assert elos[1] > 60             # tras ganar 5-0, A llega con más ventaja que al principio


def test_forma_solo_usa_partidos_anteriores():
    filas = [partido(1, "2024-09-01", "A", "B", 3, 0),
             partido(2, "2024-09-08", "A", "B", 0, 0)]
    forma, _ = M.forma(filas)
    assert forma[0] == 0.0          # el primer partido no tiene historia
    assert forma[1] > 0             # A llega con una victoria
