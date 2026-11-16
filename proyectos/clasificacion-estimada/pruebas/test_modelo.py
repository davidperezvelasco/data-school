"""Pruebas del modelo de clasificación final (sin base de datos).

    python -m pytest pruebas -q
"""

import importlib.util
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ESPEC = importlib.util.spec_from_file_location("modelo_clasificacion", RAIZ / "modelo.py")
MODULO = importlib.util.module_from_spec(ESPEC)
ESPEC.loader.exec_module(MODULO)

ajustar = MODULO.ajustar
simular = MODULO.simular
tabla_final = MODULO.tabla_final
puntos_de = MODULO.puntos_de


def partido(jornada, local, visitante, gl, gv):
    return {"jornada": jornada, "local": local, "visitante": visitante, "gl": gl, "gv": gv}


def test_puntos_de():
    assert puntos_de(2, 0) == (3, 0)
    assert puntos_de(1, 1) == (1, 1)
    assert puntos_de(0, 3) == (0, 3)


def test_tabla_final_ordena_por_puntos_y_diferencia():
    partidos = [
        partido(1, "A", "B", 2, 0),
        partido(1, "C", "D", 1, 1),
        partido(2, "B", "C", 3, 0),
        partido(2, "D", "A", 0, 1),
    ]
    tabla = tabla_final(partidos, ["A", "B", "C", "D"])
    assert [f["equipo"] for f in tabla] == ["A", "B", "D", "C"]
    assert tabla[0]["puntos"] == 6


def test_ajuste_da_ventaja_al_equipo_mas_fuerte():
    # A gana casi todo, D pierde casi todo; el modelo debe poner a A por delante de D
    partidos = []
    jornada = 1
    for _ in range(6):
        partidos += [
            partido(jornada, "A", "B", 3, 0), partido(jornada, "C", "D", 2, 0),
            partido(jornada, "A", "C", 2, 0), partido(jornada, "B", "D", 1, 0),
            partido(jornada, "A", "D", 4, 0), partido(jornada, "B", "C", 1, 1),
        ]
        jornada += 1
    ajuste = ajustar(partidos, hasta_jornada=6)
    assert ajuste["ataque"]["A"] > ajuste["ataque"]["D"]
    assert ajuste["gamma"] > 1.0          # hay ventaja de jugar en casa


def test_simular_reparte_puntos_entre_equipos():
    partidos = [partido(j, "A", "B", 1, 1) for j in range(1, 7)]
    ajuste = ajustar(partidos, hasta_jornada=6)
    pendientes = [partido(7, "A", "B", None, None), partido(8, "B", "A", None, None)]
    resultado = simular(ajuste, pendientes, equipos=["A", "B"], simulaciones=200, semilla=7)
    for equipo in ("A", "B"):
        assert resultado[equipo]["simulaciones"] == 200
        assert 0.0 <= resultado[equipo]["p_champion"] <= 1.0
        assert 0 <= resultado[equipo]["puntos_medios"] <= 6.0
    assert abs(resultado["A"]["p_champion"] + resultado["B"]["p_champion"] - 1.0) < 1e-9


def test_simulacion_es_reproducible_con_la_misma_semilla():
    partidos = [partido(j, "A", "B", 2, 1) for j in range(1, 7)]
    ajuste = ajustar(partidos, hasta_jornada=6)
    pendientes = [partido(7, "A", "B", None, None)]
    uno = simular(ajuste, pendientes, equipos=["A", "B"], simulaciones=100, semilla=3)
    dos = simular(ajuste, pendientes, equipos=["A", "B"], simulaciones=100, semilla=3)
    assert uno == dos
