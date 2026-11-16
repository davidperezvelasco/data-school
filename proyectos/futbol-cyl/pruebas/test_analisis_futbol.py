"""Pruebas del cálculo de puntos esperados y del ranking de equipos (sin base de datos).

    python -m pytest pruebas -q

El modelo: los puntos por partido se ajustan por mínimos cuadrados a la diferencia de goles
por partido de todos los equipos, y se recortan a [0, 3]. Así «esperado» significa «lo que
suelen sacar los equipos con esa diferencia de goles», no una cuenta teórica.
"""

import importlib.util
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ESPEC = importlib.util.spec_from_file_location("analisis_futbol", RAIZ / "analisis.py")
MODULO = importlib.util.module_from_spec(ESPEC)
ESPEC.loader.exec_module(MODULO)

ajustar = MODULO.ajustar
puntos_esperados = MODULO.puntos_esperados
residuos = MODULO.residuos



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


def test_ajuste_recupera_una_recta_exacta():
    # puntos/partido = 1,5 + 0,2 * (diferencia de goles/partido)
    filas = []
    for gd in (-10, -5, 0, 5, 10):
        for partidos in (20, 30):
            gf = 20 + gd // 2 + 10
            ga = 20 - gd // 2 + 10
            filas.append(equipo(partidos=partidos, gf=gf, ga=ga,
                                puntos=round((1.5 + 0.2 * ((gf - ga) / partidos)) * partidos)))
    a, b = ajustar(filas)
    assert abs(a - 1.5) < 0.01
    assert abs(b - 0.2) < 0.01


def test_puntos_esperados_se_recortan_entre_cero_y_tres_por_partido():
    # con a=1,5 y b=0,2 el suelo se toca a partir de -7,5 goles por partido de diferencia
    assert puntos_esperados(0, 200, 20, 1.5, 0.2) == 0.0         # suelo
    assert puntos_esperados(400, 0, 20, 1.5, 0.2) == 60.0        # techo: 3 por partido


def test_mas_diferencia_de_goles_mas_puntos_esperados():
    flojo = puntos_esperados(10, 40, 20, 1.5, 0.2)
    medio = puntos_esperados(25, 25, 20, 1.5, 0.2)
    fuerte = puntos_esperados(40, 10, 20, 1.5, 0.2)
    assert flojo < medio < fuerte


def test_residuo_positivo_si_rinde_por_encima():
    # Una recta clara (-1, 0, +1 de diferencia de goles) y dos equipos que se salen de ella.
    filas = [
        equipo(equipo="Base flojo", gf=10, ga=30, puntos=26),
        equipo(equipo="Base medio", gf=20, ga=20, puntos=30),
        equipo(equipo="Base fuerte", gf=30, ga=10, puntos=34),
        equipo(equipo="Rinde más", gf=20, ga=20, puntos=56),
        equipo(equipo="Rinde menos", gf=20, ga=20, puntos=4),
    ]
    tabla = residuos(filas, minimo=10)
    assert tabla[0]["equipo"] == "Rinde más"
    assert tabla[0]["residuo"] > 0
    assert tabla[-1]["equipo"] == "Rinde menos"
    assert tabla[-1]["residuo"] < 0


def test_residuo_por_partido_no_depende_del_tamano_del_grupo():
    # Dos equipos idénticos salvo el número de partidos: el residuo por partido debe coincidir
    a = residuos([equipo(partidos=20, gf=30, ga=30, puntos=30)], minimo=10)[0]
    b = residuos([equipo(partidos=40, gf=60, ga=60, puntos=60)], minimo=10)[0]
    assert abs(a["residuo_por_partido"] - b["residuo_por_partido"]) < 0.01


def test_equipos_en_el_suelo_o_el_techo_del_modelo_no_entran():
    # Si la diferencia de goles es tan extrema que la recta se recorta, el modelo no dice
    # nada de ese equipo: su residuo sería un artefacto del recorte, no rendimiento.
    filas = [
        equipo(equipo="Base", gf=20, ga=20, puntos=30),
        equipo(equipo="Suelo", gf=0, ga=200, puntos=10),
        equipo(equipo="Techo", gf=200, ga=0, puntos=50),
    ]
    # Con ajuste fijo se ve el recorte: sin él, la recta se retuerce para pasar por los extremos.
    nombres = [f["equipo"] for f in residuos(filas, minimo=10, ajuste=(1.5, 0.2))]
    assert "Suelo" not in nombres
    assert "Techo" not in nombres


def test_minimo_de_partidos_filtra_grupos_pequenos():
    assert residuos([equipo(partidos=5)], minimo=10) == []


def test_filas_con_huecos_no_se_evaluan():
    filas = [equipo(partidos=None), equipo(gf=None), equipo(puntos="")]
    assert residuos(filas, minimo=10) == []
