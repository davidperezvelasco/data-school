"""Pruebas de las métricas y del modelo (sin base de datos).

    python -m pytest pruebas -q
"""

import importlib.util
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
ESPEC = importlib.util.spec_from_file_location("modelos_clasificacion", RAIZ / "modelos.py")
MODULO = importlib.util.module_from_spec(ESPEC)
ESPEC.loader.exec_module(MODULO)

log_loss = MODULO.log_loss
brier = MODULO.brier
probabilidades_poisson = MODULO.probabilidades_poisson
tau_dixon_coles = MODULO.tau_dixon_coles
RESULTADOS = MODULO.RESULTADOS


def test_log_loss_de_una_prediccion_perfecta_es_cero():
    assert log_loss([[1.0, 0.0, 0.0]], [0]) < 1e-9


def test_log_loss_penaliza_la_prediccion_segura_y_falsa():
    segura = log_loss([[0.98, 0.01, 0.01]], [2])
    floja = log_loss([[0.4, 0.3, 0.3]], [2])
    assert segura > floja > 0


def test_brier_es_cero_si_aciertas_con_certeza():
    assert brier([[0.0, 1.0, 0.0]], [1]) == 0.0


def test_brier_suma_las_tres_clases():
    # predicción uniforme y resultado local: (2/3)^2 + (1/3)^2 + (1/3)^2
    assert abs(brier([[1/3, 1/3, 1/3]], [0]) - (4/9 + 1/9 + 1/9)) < 1e-9


def test_probabilidades_poisson_suman_uno():
    for lh, la in [(1.4, 1.1), (0.6, 2.3), (2.5, 0.4)]:
        p = probabilidades_poisson(lh, la)
        assert abs(sum(p) - 1.0) < 1e-4
        assert all(0 <= x <= 1 for x in p)


def test_dixon_coles_con_rho_cero_es_poisson():
    assert probabilidades_poisson(1.4, 1.1, rho=0.0) == probabilidades_poisson(1.4, 1.1)


def test_dixon_coles_corrige_los_marcadores_bajos():
    base = probabilidades_poisson(1.2, 1.0)
    corregido = probabilidades_poisson(1.2, 1.0, rho=0.1)
    assert abs(sum(corregido) - 1.0) < 1e-4
    assert tau_dixon_coles(0, 0, 1.2, 1.0, 0.1) < 1.0        # 0-0 menos probable
    assert tau_dixon_coles(1, 1, 1.2, 1.0, 0.1) < 1.0        # 1-1 también
    assert tau_dixon_coles(0, 1, 1.2, 1.0, 0.1) > 1.0        # 0-1 más
    assert base != corregido


def test_probabilidades_poisson_favorecen_al_que_mas_marca():
    local = probabilidades_poisson(2.0, 0.8)
    visitante = probabilidades_poisson(0.8, 2.0)
    assert local[0] > local[2]
    assert visitante[2] > visitante[0]
