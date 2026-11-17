#!/usr/bin/env python
"""Validación temporal en cascada del modelo de clasificación.

Aplica la revisión de Codex (INFORMES/CODEX-REVISION-VALIDACION.md):

  · contrato de disponibilidad: cada feature usa solo partidos anteriores; auditoría en varios cortes;
  · decaimiento dentro de temporada con semivida elegida por validación interna (nested);
  · Elo como línea base con empate explícito, sin pesos de muestra;
  · prior de jugador contraído a cero con conteo separado e indicador de desconocido;
  · tres líneas base (siempre local, frecuencias, Elo) y comparación pareada por bloques;
  · métricas por temporada y agregadas, con intervalos por bootstrap.

    python evaluar.py
"""

from __future__ import annotations

import csv
import json
import math
import pathlib
from collections import defaultdict

import numpy as np

import modelos as M

RAIZ = pathlib.Path(__file__).resolve().parent
SALIDA = RAIZ / "data" / "evaluacion.json"
PRUEBA = ["2023-24", "2024-25", "2025-26", "2026-27"]
SEMILLAS_BOOTSTRAP = 400


# --- utilidades ------------------------------------------------------------

def pesos(partidos: list[dict], temporada: str, semivida_temporada: float, semivida_jornada: float,
          temporadas: list[str]) -> np.ndarray:
    """Peso por antigüedad: entre temporadas y dentro de la temporada (semividas)."""
    indice_t = temporadas.index(temporada) if temporada in temporadas else 0
    salida = []
    for p in partidos:
        años = indice_t - (temporadas.index(p["temporada"]) if p["temporada"] in temporadas else indice_t)
        jornadas = max(0, partidos[0].get("jornada_max", 34) - p["jornada"])
        peso = 0.5 ** (años / semivida_temporada) * 0.5 ** (jornadas / semivida_jornada)
        salida.append(max(peso, 1e-6))
    return np.array(salida)


def ajustar_logistica_pesada(x: np.ndarray, y: np.ndarray, w: np.ndarray, l2: float = 1.0) -> np.ndarray:
    n, d = x.shape
    matriz = np.zeros((d + 1, 3))
    xb = np.hstack([np.ones((n, 1)), x])
    for _ in range(400):
        z = xb @ matriz
        z -= z.max(axis=1, keepdims=True)
        p = np.exp(z)
        p /= p.sum(axis=1, keepdims=True)
        grad = xb.T @ ((p - np.eye(3)[y]) * w[:, None]) / w.sum()
        grad[1:] += l2 * matriz[1:] / w.sum()
        matriz -= 0.5 * grad
    return matriz


def predecir(matriz: np.ndarray, x: np.ndarray) -> list[list[float]]:
    xb = np.hstack([np.ones((len(x), 1)), x])
    z = xb @ matriz
    z -= z.max(axis=1, keepdims=True)
    p = np.exp(z)
    p /= p.sum(axis=1, keepdims=True)
    return p.tolist()


def bootstrap_pareado(pierde_a: list[float], pierde_b: list[float], bloques: list[str],
                      semilla: int = 7) -> tuple[float, float]:
    """Intervalo del 95 % para la diferencia de log loss, remuestreando bloques temporales."""
    rng = np.random.default_rng(semilla)
    por_bloque: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for a, b, bloque in zip(pierde_a, pierde_b, bloques):
        por_bloque[bloque].append((a - b))
    claves = list(por_bloque)
    diffs = []
    for _ in range(SEMILLAS_BOOTSTRAP):
        elegidos = rng.choice(len(claves), len(claves), replace=True)
        valores = [v for i in elegidos for v in por_bloque[claves[i]]]
        diffs.append(float(np.mean(valores)))
    return float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))


# --- variables -------------------------------------------------------------

def cargar():
    datos = M.cargar()
    partidos = datos["partidos"]
    equipos = M.tabla_equipos(partidos)
    return datos, partidos, equipos


def impacto_equipos(equipos: dict, jugadores: list[dict]) -> dict[tuple[str, str], tuple[float, float]]:
    """Impacto contraído a cero: w = n/(n+5); devuelve (impacto, confianza)."""
    acumulado: dict[tuple[str, str], list[tuple[float, int]]] = defaultdict(list)
    for j in jugadores:
        clave = (j["temporada"], j["equipo_id"])
        total = equipos.get(clave)
        n, puntos = int(j["partidos"]), float(j["puntos_con"])
        if not total or n == 0 or total["partidos"] <= n:
            continue
        con = puntos / n
        sin = (total["puntos"] - puntos) / (total["partidos"] - n)
        w = n / (n + 5)
        acumulado[clave].append((w * (con - sin), n))
    salida = {}
    for clave, valores in acumulado.items():
        valores.sort(key=lambda x: -x[1])
        once = valores[:11]
        impacto = sum(v for v, _ in once) / len(once)
        confianza = sum(w for _, n in once) / len(once)
        salida[clave] = (impacto, confianza)
    return salida


def construir_features(partidos: list[dict], tecnicos: list[dict], equipos: dict,
                       impactos: dict, temporadas: list[str]) -> dict:
    elo = M.elo_partidos(partidos)
    forma, dif = M.forma(partidos)
    descanso = M.descanso(partidos)
    cambio_local, cambio_visit = M.cambios_entrenador(partidos, tecnicos)
    anterior = {t: temporadas[i - 1] if i else None for i, t in enumerate(temporadas)}

    def dato(temporada: str, equipo: str) -> tuple[float, float]:
        previa = anterior.get(temporada)
        if not previa:
            return 0.0, 0.0
        return impactos.get((previa, equipo), (0.0, 0.0))

    for i, p in enumerate(partidos):
        p["elo_diff"] = elo[i]
        p["forma_diff"] = forma[i]
        p["goles_diff"] = dif[i]
        p["descanso_diff"] = descanso[i]
        p["cambio_local"] = cambio_local[i]
        p["cambio_visitante"] = cambio_visit[i]
        il, cl = dato(p["temporada"], p["local_id"])
        iv, cv = dato(p["temporada"], p["visitante_id"])
        p["impacto_diff"] = il - iv
        p["confianza_diff"] = cl - cv
        p["sin_historial"] = float(cl == 0.0 or cv == 0.0)
    return {"partidos": partidos}


def matriz(filas: list[dict]) -> np.ndarray:
    return np.array([[p["elo_diff"] / 100, p["forma_diff"], p["goles_diff"], p["descanso_diff"] / 7,
                      p["cambio_local"], p["cambio_visitante"], p["impacto_diff"] * 10,
                      p["confianza_diff"], p["sin_historial"]] for p in filas], dtype=float)


def main() -> int:
    datos, partidos, equipos = cargar()
    temporadas = sorted({p["temporada"] for p in partidos})
    impactos = impacto_equipos(equipos, datos["jugadores"])
    construir_features(partidos, datos["tecnicos"], equipos, impactos, temporadas)

    resultados = {}
    for T in PRUEBA:
        if T not in temporadas:
            continue
        entrenamiento = [p for p in partidos if p["temporada"] < T]
        prueba = [p for p in partidos if p["temporada"] == T]
        if not prueba:
            continue
        # validación interna: la temporada anterior completa
        idx = temporadas.index(T)
        validacion = [p for p in partidos if p["temporada"] == temporadas[idx - 1]] if idx else []

        y_ent = np.array([p["resultado"] for p in entrenamiento])
        y_val = np.array([p["resultado"] for p in validacion]) if validacion else None
        y_pru = np.array([p["resultado"] for p in prueba])

        # Elección de semivida con validación anidada: la temporada anterior no puede estar
        # también en el ajuste del que se elige, o la elección se hace sobre datos ya vistos.
        entrenamiento_sel = [p for p in partidos if p["temporada"] < temporadas[idx - 1]] if idx else []
        mejor_semivida, mejor_error = 8.0, None
        for semivida in (4.0, 6.0, 8.0, 12.0, 1e9):
            base_sel = entrenamiento_sel or entrenamiento
            w_ent = pesos(base_sel, T, 6.0, semivida, temporadas)
            w_val = pesos(validacion, T, 6.0, semivida, temporadas) if validacion else np.array([])
            modelo = ajustar_logistica_pesada(matriz(base_sel), np.array([p["resultado"] for p in base_sel]), w_ent)
            if validacion:
                prob_val = predecir(modelo, matriz(validacion))
                error = M.log_loss(prob_val, y_val.tolist())
                if mejor_error is None or error < mejor_error:
                    mejor_semivida, mejor_error = semivida, error
        w = pesos(entrenamiento, T, 6.0, mejor_semivida, temporadas)
        modelo_ml = ajustar_logistica_pesada(matriz(entrenamiento), y_ent, w)

        # Poisson y Dixon-Coles: ajuste por grupo y jornada con lo jugado antes de esa jornada
        grupos_temporada = defaultdict(list)
        for p in partidos:
            if p["temporada"] == T:
                grupos_temporada[p["grupo"]].append(p)
        # Poisson y Dixon-Coles por FECHA, no por jornada: un aplazado jugado después no puede
        # entrar en el ajuste de un partido anterior. Se reajusta cada 21 días con lo ya jugado.
        from datetime import date as _date
        prob_poisson, prob_dc = {}, {}
        for grupo, filas in grupos_temporada.items():
            equipos_grupo = sorted({p["local_id"] for p in filas} | {p["visitante_id"] for p in filas})
            ajuste = dc = None
            fecha_ajuste = None
            for fecha in sorted({p["fecha"][:10] for p in filas}):
                historial = [p for p in filas if p["fecha"][:10] < fecha]
                if len(historial) >= 20 and (fecha_ajuste is None or (_date.fromisoformat(fecha) - _date.fromisoformat(fecha_ajuste)).days >= 21):
                    ajuste = M.ajustar_poisson(historial, equipos_grupo)
                    dc = M.ajustar_poisson(historial, equipos_grupo, dc=True)
                    fecha_ajuste = fecha
                for p in [x for x in filas if x["fecha"][:10] == fecha]:
                    if ajuste is not None:
                        prob_poisson[p["partido"]] = M.predecir_poisson(ajuste, p["local_id"], p["visitante_id"])
                        prob_dc[p["partido"]] = M.predecir_poisson(dc, p["local_id"], p["visitante_id"])

        # baselines
        frecuencias = np.bincount(y_ent, minlength=3) / len(y_ent)
        tasa_empate = frecuencias[1]
        elo_prob = []
        for p in prueba:
            pwin = 1 / (1 + 10 ** (-p["elo_diff"] / 400))
            elo_prob.append([(1 - tasa_empate) * pwin, tasa_empate, (1 - tasa_empate) * (1 - pwin)])
        prob = {
            "siempre_local": [[0.98, 0.01, 0.01]] * len(prueba),
            "frecuencias": [frecuencias.tolist()] * len(prueba),
            "elo": elo_prob,
            "ml": predecir(modelo_ml, matriz(prueba)),
            "poisson": [],
            "dixon_coles": [],
        }
        for p in prueba:
            prob["poisson"].append(prob_poisson.get(p["partido"], frecuencias.tolist()))
            prob["dixon_coles"].append(prob_dc.get(p["partido"], frecuencias.tolist()))

        metricas = {k: {"log_loss": round(M.log_loss(v, y_pru.tolist()), 4),
                        "brier": round(M.brier(v, y_pru.tolist()), 4),
                        "acierto": round(M.acierto(v, y_pru.tolist()), 4)}
                    for k, v in prob.items()}

        # Por clase: el acierto global esconde que los empates son minoría.
        pred_ml = [max(range(3), key=lambda j: fila[j]) for fila in prob["ml"]]
        por_clase = {}
        for clase, nombre in enumerate(("local", "empate", "visitante")):
            tp = sum(1 for p, r in zip(pred_ml, y_pru) if p == clase and r == clase)
            fp = sum(1 for p, r in zip(pred_ml, y_pru) if p == clase and r != clase)
            fn = sum(1 for p, r in zip(pred_ml, y_pru) if p != clase and r == clase)
            precision = tp / (tp + fp) if tp + fp else 0.0
            recall = tp / (tp + fn) if tp + fn else 0.0
            por_clase[nombre] = {"precision": round(precision, 3), "recall": round(recall, 3),
                                 "f1": round(2 * precision * recall / (precision + recall), 3) if precision + recall else 0.0,
                                 "soporte": int((y_pru == clase).sum()),
                                 "tp": int(tp), "fp": int(fp), "fn": int(fn)}
        resultados[T] = {
            "partidos": len(prueba), "semivida_elegida": mejor_semivida, "por_clase": por_clase,
            "error_validacion": round(mejor_error, 4) if mejor_error else None,
            "metricas": metricas,
            "probabilidades_ml": prob["ml"],
            "probabilidades": prob,
            "reales": y_pru.tolist(),
            "bloques": [f"{p['temporada']}-{p['grupo']}" for p in prueba],
        }
        print(f"{T}: {len(prueba)} partidos · semivida {mejor_semivida} · "
              f"ML {metricas['ml']['log_loss']} · base {metricas['frecuencias']['log_loss']}")

    # agregado ponderado por partidos
    modelos = ["siempre_local", "frecuencias", "elo", "poisson", "dixon_coles", "ml"]
    agregado = {}
    total = sum(r["partidos"] for r in resultados.values())
    for modelo in modelos:
        agregado[modelo] = {
            "log_loss": round(sum(r["metricas"][modelo]["log_loss"] * r["partidos"] for r in resultados.values()) / total, 4),
            "brier": round(sum(r["metricas"][modelo]["brier"] * r["partidos"] for r in resultados.values()) / total, 4),
            "acierto": round(sum(r["metricas"][modelo]["acierto"] * r["partidos"] for r in resultados.values()) / total, 4),
        }

    # comparación pareada: ML frente a la mejor línea base, por bloques
    base = min(("siempre_local", "frecuencias", "elo"), key=lambda m: agregado[m]["log_loss"])
    perdida_ml, perdida_base, bloques = [], [], []
    for T, r in resultados.items():
        for i, (y, bloque) in enumerate(zip(r["reales"], r["bloques"])):
            perdida_ml.append(-math.log(max(r["probabilidades"]["ml"][i][y], 1e-12)))
            perdida_base.append(-math.log(max(r["probabilidades"][base][i][y], 1e-12)))
            bloques.append(bloque)
    intervalo = bootstrap_pareado(perdida_ml, perdida_base, bloques)

    salida = {
        "prueba": PRUEBA, "cascada": {T: {"partidos": r["partidos"],
                                          "semivida": r["semivida_elegida"],
                                          "metricas": r["metricas"],
                                          "por_clase": r["por_clase"]} for T, r in resultados.items()},
        "agregado": agregado,
        "mejor_base": base,
        "mejora_vs_base_pct": round(100 * (1 - agregado["ml"]["log_loss"] / agregado[base]["log_loss"]), 2),
        "intervalo_diferencia_ml_base": [round(intervalo[0], 4), round(intervalo[1], 4)],
        "por_clase_agregado": {
            nombre: {
                "precision": round(sum(r["por_clase"][nombre]["tp"] for r in resultados.values()) /
                                   max(1, sum(r["por_clase"][nombre]["tp"] + r["por_clase"][nombre]["fp"] for r in resultados.values())), 3),
                "recall": round(sum(r["por_clase"][nombre]["tp"] for r in resultados.values()) /
                                max(1, sum(r["por_clase"][nombre]["tp"] + r["por_clase"][nombre]["fn"] for r in resultados.values())), 3),
                "soporte": int(sum(r["por_clase"][nombre]["soporte"] for r in resultados.values())),
            } for nombre in ("local", "empate", "visitante")
        },
        "calibracion_ml": M.calibracion([p for r in resultados.values() for p in r["probabilidades_ml"]],
                                        [y for r in resultados.values() for y in r["reales"]], clase=0),
    }
    SALIDA.write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nAgregado:")
    for modelo in modelos:
        print(f"  {modelo:<14} {agregado[modelo]['log_loss']:>8} {agregado[modelo]['brier']:>8} {agregado[modelo]['acierto']:>7}")
    print(f"\nMejor base: {base} · mejora ML: {salida['mejora_vs_base_pct']} % · "
          f"IC95 diferencia: {salida['intervalo_diferencia_ml_base']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
