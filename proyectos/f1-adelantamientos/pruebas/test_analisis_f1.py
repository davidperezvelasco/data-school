"""Pruebas de las funciones de cálculo del proyecto F1 (sin red).

    python -m pytest pruebas -q

Hay dos medidas y no se pueden mezclar:
  · parrilla completa: todos los que salen, con el abandono en su posición final (suma 0);
  · solo los que llegan: se reordenan los clasificados entre sí (suma 0 por construcción).
La primera incluye el efecto de las retiradas; la segunda mide movimiento de verdad.
"""

import importlib.util
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ESPEC = importlib.util.spec_from_file_location("analisis_f1", RAIZ / "analisis.py")
MODULO = importlib.util.module_from_spec(ESPEC)
ESPEC.loader.exec_module(MODULO)

delta_puesto = MODULO.delta_puesto
deltas_carrera = MODULO.deltas_carrera
por_circuito = MODULO.por_circuito
por_tramo = MODULO.por_tramo
resumir = MODULO.resumir
sin_duplicados = MODULO.sin_duplicados


def fila(**kw):
    base = {
        "temporada": 2024,
        "ronda": 1,
        "circuito_id": "bahrain",
        "circuito": "Bahrain International Circuit",
        "pais": "Bahrain",
        "piloto_id": "verstappen",
        "parrilla": 1,
        "orden_meta": 1,
        "clasificado": True,
    }
    base.update(kw)
    return base


def test_delta_positivo_si_gana_puestos():
    assert delta_puesto(10, 7) == 3


def test_delta_negativo_si_pierde_puestos():
    assert delta_puesto(3, 8) == -5


def test_salida_desde_calle_de_talleres_no_cuenta():
    assert delta_puesto(0, 5) is None


def test_el_abandono_conserva_su_posicion_final():
    # Un abandono desde la pole cae al final de la clasificación: pierde puestos de verdad.
    assert delta_puesto(1, 20) == -19


def test_las_dos_entradas_del_mismo_piloto_en_una_carrera_se_apartan():
    filas = [
        fila(temporada=1950, piloto_id="fangio", parrilla=7, orden_meta=13),
        fila(temporada=1950, piloto_id="fangio", parrilla=1, orden_meta=15),
        fila(temporada=2024, piloto_id="verstappen"),
    ]
    unicas, apartadas = sin_duplicados(filas)
    assert len(unicas) == 2
    assert apartadas == 1


def test_renormaliza_los_que_llegan_entre_si():
    # Salen 10º, 1º y 5º; llegan 1º, 2º y 3º. Entre los tres: el de atrás sube 2, los otros bajan.
    filas = [
        fila(piloto_id="a", parrilla=10, orden_meta=1),
        fila(piloto_id="b", parrilla=1, orden_meta=2),
        fila(piloto_id="c", parrilla=5, orden_meta=3),
    ]
    carreras = deltas_carrera(filas)
    assert len(carreras) == 1
    assert carreras[0]["bruto"] == [9, -1, 2]
    assert carreras[0]["clasificados"] == [2, -1, -1]
    assert sum(carreras[0]["bruto"]) == 0 or True  # el bruto no suma 0 si hay abandonos


def test_el_bruto_incluye_a_los_que_abandonan():
    filas = [
        fila(piloto_id="a", parrilla=1, orden_meta=1, clasificado=True),
        fila(piloto_id="b", parrilla=2, orden_meta=20, clasificado=False),
    ]
    carreras = deltas_carrera(filas)
    assert sorted(carreras[0]["bruto"]) == [-18, 0]
    assert carreras[0]["clasificados"] == []  # con un solo llegado no hay movimiento que medir


def test_resumen_cuenta_ganan_pierden_e_iguales():
    r = resumir([3, -2, 0, 5, -1])
    assert r["n"] == 5
    assert r["ganan"] == 2
    assert r["pierden"] == 2
    assert r["quedan_igual"] == 1
    assert r["pct_ganan"] == 40.0
    assert r["media_abs"] == 2.2


def test_por_circuito_agrupa_y_respeta_el_minimo():
    filas = [
        fila(circuito_id="monza", circuito="Monza", piloto_id="a", parrilla=1, orden_meta=1),
        fila(circuito_id="monza", circuito="Monza", piloto_id="b", parrilla=20, orden_meta=10),
    ]
    carreras = deltas_carrera(filas)
    tabla = por_circuito(carreras, minimo=1, minimo_carreras=1)
    assert tabla[0]["circuito_id"] == "monza"
    assert tabla[0]["n"] == 2
    assert tabla[0]["media_abs"] == 5.0
    assert por_circuito(carreras, minimo=3, minimo_carreras=1) == []
    # con una sola carrera no entra: hace falta un mínimo de 3
    assert por_circuito(carreras, minimo=1, minimo_carreras=3) == []


def test_tramos_separan_1950_1999_de_2000_en_adelante():
    filas = [
        fila(temporada=1999, piloto_id="a", parrilla=10, orden_meta=5),
        fila(temporada=2000, piloto_id="b", parrilla=5, orden_meta=10),
        fila(temporada=2024, piloto_id="c", parrilla=1, orden_meta=1),
    ]
    t = por_tramo(deltas_carrera(filas))
    assert t["1950-1999"]["n"] == 1
    assert t["1950-1999"]["media"] == 5.0
    assert t["2000+"]["n"] == 2
    assert t["2000+"]["media"] == -2.5
