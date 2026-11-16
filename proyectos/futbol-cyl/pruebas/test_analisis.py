"""Pruebas del cálculo de puntos esperados y del ranking de equipos (sin base de datos).

    python -m pytest pruebas -q
"""

import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from analisis import puntos_esperados, residuos  # noqa: E402


def equipo(**kw):
    base = {
        "temporada": "2024-25",
        "categoria": "aficionados",
        "nombre_publicado": "1ª División Provincial de Aficionados",
        "equipo": "Equipo A",
        "partidos": 20,
        "gf": 30,
        "ga": 30,
        "puntos": 30,
    }
    base.update(kw)
    return base


def test_sin_goles_es_empate_a_cero():
    # 0-0 en un partido: un punto esperado, ni más ni menos
    assert puntos_esperados(0, 0, 1) == 1.0


def test_mas_goles_a_favor_suben_los_puntos_esperados():
    flojo = puntos_esperados(10, 40, 20)
    medio = puntos_esperados(25, 25, 20)
    fuerte = puntos_esperados(40, 10, 20)
    assert flojo < medio < fuerte


def test_los_puntos_esperados_estan_en_rango():
    for gf, ga in [(0, 0), (10, 40), (40, 10), (25, 25)]:
        xp = puntos_esperados(gf, ga, 20)
        assert 0.0 <= xp <= 60.0


def test_equipo_muy_goleador_no_se_queda_sin_probabilidad():
    # 300 goles en 22 partidos (alevín) son 13,6 goles por partido: truncar la Poisson
    # en 12 deja la probabilidad a cero y hunde los puntos esperados. Debe dar casi 3/n.
    xp = puntos_esperados(300, 3, 22)
    assert xp > 55.0


def test_residuo_positivo_si_rinde_por_encima():
    filas = [
        equipo(equipo="Rinde más", gf=40, ga=10, puntos=52),
        equipo(equipo="Rinde menos", gf=10, ga=40, puntos=8),
    ]
    tabla = residuos(filas, minimo=10)
    assert tabla[0]["equipo"] == "Rinde más"
    assert tabla[0]["residuo"] > 0
    assert tabla[1]["residuo"] < 0


def test_residuo_por_partido_no_depende_del_tamano_del_grupo():
    # Dos equipos idénticos salvo el número de partidos: el residuo por partido debe coincidir
    a = residuos([equipo(partidos=20, gf=30, ga=30, puntos=30)], minimo=10)[0]
    b = residuos([equipo(partidos=40, gf=60, ga=60, puntos=60)], minimo=10)[0]
    assert abs(a["residuo_por_partido"] - b["residuo_por_partido"]) < 0.01


def test_minimo_de_partidos_filtra_grupos_pequenos():
    assert residuos([equipo(partidos=5)], minimo=10) == []
