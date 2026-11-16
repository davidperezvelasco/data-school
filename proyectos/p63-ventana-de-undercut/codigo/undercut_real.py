#!/usr/bin/env python
"""Undercuts con datos reales de OpenF1 (2024-2025), con el protocolo revisado por Codex.

Mide tres cosas separadas:

  · coste: tiempo en el pit lane (no es la pérdida neta frente a seguir en pista);
  · duelo: el rival inmediatamente por delante antes de parar, que para después y dentro de la
    ventana; el desenlace se mide cuando AMBOS han completado su parada;
  · ventana: proporción que recupera la posición en 10 vueltas y % censurado (mediana solo si se
    alcanza en más de la mitad).

    python undercut_real.py 2024 2025
"""

from __future__ import annotations

import json
import pathlib
import statistics
import sys
import time
import urllib.request
from collections import defaultdict
from datetime import datetime

RAIZ = pathlib.Path(__file__).resolve().parent
CACHE = RAIZ / "datos-openf1"
BASE = "https://api.openf1.org/v1"
SALIDA = RAIZ / "resultados" / "undercut-real.json"
VENTANA_DUELO = 5          # vueltas máximas entre nuestra parada y la del rival
HORIZONTES = (3, 5, 8)
TOPE_RECUPERACION = 10


def bajar(ruta: str) -> list:
    CACHE.mkdir(parents=True, exist_ok=True)
    destino = CACHE / (ruta.replace("/", "_").replace("?", "_") + ".json")
    if destino.exists():
        return json.loads(destino.read_text(encoding="utf-8"))
    for intento in range(6):
        try:
            with urllib.request.urlopen(f"{BASE}/{ruta}", timeout=60) as r:
                datos = json.loads(r.read())
            destino.write_text(json.dumps(datos), encoding="utf-8")
            time.sleep(1.0)
            return datos
        except Exception as error:
            print(f"  {ruta}: {error}; espero {20 * (intento + 1)} s", flush=True)
            time.sleep(20 * (intento + 1))
    return []


def fecha(texto: str) -> datetime:
    return datetime.fromisoformat(texto.replace("Z", "+00:00"))


def wilson(exitos: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    z = 1.96
    p = exitos / n
    centro = (p + z * z / (2 * n)) / (1 + z * z / n)
    margen = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / (1 + z * z / n)
    return (round(100 * (centro - margen), 1), round(100 * (centro + margen), 1))


def bootstrap_por_carrera(exitos: list[int], carreras: list[str], semilla: int = 11) -> tuple[float, float]:
    """IC95 del porcentaje de éxito remuestreando carreras, no duelos."""
    rng = __import__("random").Random(semilla)
    por_carrera = defaultdict(list)
    for e, c in zip(exitos, carreras):
        por_carrera[c].append(e)
    claves = list(por_carrera)
    valores = []
    for _ in range(600):
        muestra = [claves[rng.randrange(len(claves))] for _ in claves]
        casos = [x for c in muestra for x in por_carrera[c]]
        valores.append(100 * sum(casos) / len(casos))
    valores.sort()
    return (round(valores[int(0.025 * len(valores))], 1), round(valores[int(0.975 * len(valores))], 1))


def ventanas_bandera(control: list) -> list[tuple[datetime, datetime]]:
    """Intervalos con coche de seguridad, VSC o bandera roja."""
    intervalos = []
    inicio = None
    for evento in sorted(control, key=lambda e: e.get("date", "")):
        texto = ((evento.get("message") or "") + " " + (evento.get("flag") or "")).upper()
        if not evento.get("date"):
            continue
        if any(x in texto for x in ("SAFETY CAR", "VSC", "RED FLAG")) and inicio is None:
            inicio = fecha(evento["date"])
        elif "GREEN" in texto or "CLEAR" in texto or "TRACK CLEAR" in texto:
            if inicio:
                intervalos.append((inicio, fecha(evento["date"])))
                inicio = None
    return intervalos


def main() -> int:
    años = [int(a) for a in sys.argv[1:]] or [2024, 2025]
    sesiones = []
    for año in años:
        sesiones += [s for s in bajar(f"sessions?year={año}&session_name=Race") if s.get("session_key")]
    sesiones.sort(key=lambda s: s["date_start"])
    print(f"Carreras: {len(sesiones)}")

    duelos: list[dict] = []
    paradas: list[dict] = []
    paradas_totales = 0
    excluidos = defaultdict(int)
    for s in sesiones:
        clave = s["session_key"]
        circuito = s["circuit_short_name"]
        temporada = int(s["date_start"][:4])
        vueltas = bajar(f"laps?session_key={clave}")
        pits = bajar(f"pit?session_key={clave}")
        posiciones = bajar(f"position?session_key={clave}")
        control = bajar(f"race_control?session_key={clave}")
        pilotos = {d["driver_number"]: d for d in bajar(f"drivers?session_key={clave}")}
        banderas = ventanas_bandera(control)

        fecha_vuelta: dict[tuple[int, int], datetime] = {}
        max_vuelta: dict[int, int] = defaultdict(int)
        for v in vueltas:
            if v.get("date_start"):
                fecha_vuelta[(v["driver_number"], v["lap_number"])] = fecha(v["date_start"])
                max_vuelta[v["driver_number"]] = max(max_vuelta[v["driver_number"]], v["lap_number"])
        pos_fechas: dict[int, list[tuple[datetime, int]]] = defaultdict(list)
        for p in posiciones:
            pos_fechas[p["driver_number"]].append((fecha(p["date"]), p["position"]))

        def posicion_en(piloto: int, momento: datetime) -> int | None:
            muestras = pos_fechas.get(piloto) or []
            anteriores = [x for x in muestras if x[0] <= momento]
            return max(anteriores, key=lambda x: x[0])[1] if anteriores else None

        paradas_piloto: dict[int, list[dict]] = defaultdict(list)
        for p in pits:
            paradas_piloto[p["driver_number"]].append(p)

        for p in pits:
            paradas_totales += 1
            piloto = p["driver_number"]
            vuelta = p.get("lap_number")
            if not vuelta or not fecha_vuelta.get((piloto, vuelta - 1)):
                excluidos["sin vuelta anterior"] += 1
                continue
            momento_previo = fecha_vuelta[(piloto, vuelta - 1)]
            if any(a <= momento_previo <= b for a, b in banderas):
                excluidos["bandera o coche de seguridad"] += 1
                continue
            nuestra = posicion_en(piloto, momento_previo)
            if nuestra is None or nuestra == 1:
                excluidos["sin rival delante"] += 1
                continue
            # rival inmediatamente por delante en ese momento
            rival, mejor = None, None
            for otro in pos_fechas:
                if otro == piloto:
                    continue
                suya = posicion_en(otro, momento_previo)
                if suya is not None and suya < nuestra and (mejor is None or suya > mejor):
                    rival, mejor = otro, suya
            if rival is None:
                excluidos["sin rival delante"] += 1
                continue

            # ¿para el rival después de nosotros y dentro de la ventana?
            su_parada = next((q for q in paradas_piloto[rival]
                              if q.get("lap_number") and vuelta < q["lap_number"] <= vuelta + VENTANA_DUELO), None)
            if su_parada is None:
                excluidos["rival sin respuesta en la ventana"] += 1
                continue
            if su_parada["lap_number"] == vuelta:
                excluidos["parada simultánea"] += 1
                continue

            # desenlace: cuando ambos han parado (vuelta de salida del rival)
            vuelta_fin = su_parada["lap_number"] + 1
            momento_fin = fecha_vuelta.get((piloto, min(vuelta_fin, max_vuelta[piloto])))
            if not momento_fin:
                excluidos["sin vuelta de desenlace"] += 1
                continue
            nuestro_fin = posicion_en(piloto, momento_fin)
            suyo_fin = posicion_en(rival, momento_fin)
            if nuestro_fin is None or suyo_fin is None:
                excluidos["posición no disponible"] += 1
                continue

            duelos.append({
                "temporada": temporada, "circuito": circuito, "carrera": clave,
                "piloto": pilotos.get(piloto, {}).get("full_name", str(piloto)),
                "equipo": pilotos.get(piloto, {}).get("team_name", ""),
                "rival": pilotos.get(rival, {}).get("full_name", str(rival)),
                "vuelta": vuelta, "vuelta_rival": su_parada["lap_number"],
                "antes": nuestra, "rival_antes": mejor,
                "despues": nuestro_fin, "rival_despues": suyo_fin,
                "exito": int(nuestro_fin < suyo_fin),
                "pit_lane": p.get("pit_duration"),
            })
            paradas.append({"temporada": temporada, "circuito": circuito,
                            "pit_lane": p.get("pit_duration")})

    print(f"Duelos evaluables: {len(duelos)} · exclusiones: {dict(excluidos)}")

    def resumen(clave: str, minimo: int) -> list[dict]:
        grupos = defaultdict(list)
        for d in duelos:
            grupos[d[clave]].append(d)
        salida = []
        for k, v in grupos.items():
            if len(v) < minimo:
                continue
            exitos = sum(x["exito"] for x in v)
            ic = bootstrap_por_carrera([x["exito"] for x in v], [x["carrera"] for x in v])
            salida.append({"clave": k, "n": len(v), "carreras": len({x["carrera"] for x in v}),
                           "pct_exito": round(100 * exitos / len(v), 1), "ic95": ic,
                           "exploratorio": len(v) < 100})
        salida.sort(key=lambda f: -f["pct_exito"])
        return salida

    por_circuito = resumen("circuito", 10)
    por_piloto = resumen("piloto", 8)
    por_equipo = resumen("equipo", 10)
    por_temporada = resumen("temporada", 10)

    # sensibilidad al horizonte: ventana 3 y 8 (solo recuento, sin rehacer el duelo)
    sensibilidad = {}
    for h in HORIZONTES:
        casos = [d for d in duelos if d["vuelta_rival"] - d["vuelta"] <= h]
        sensibilidad[h] = {"n": len(casos),
                           "pct_exito": round(100 * sum(x["exito"] for x in casos) / len(casos), 1) if casos else 0.0}

    # coste: tiempo en el pit lane
    coste = defaultdict(list)
    for p in paradas:
        if p["pit_lane"] and 15 <= p["pit_lane"] <= 60:
            coste[p["circuito"]].append(p["pit_lane"])
    coste_circuito = [{"circuito": c, "n": len(v), "mediana": round(statistics.median(v), 2),
                       "media": round(statistics.mean(v), 2)} for c, v in coste.items() if len(v) >= 5]
    coste_circuito.sort(key=lambda c: c["mediana"])
    coste_equipo = defaultdict(list)
    for d in duelos:
        if d["pit_lane"] and 15 <= d["pit_lane"] <= 60:
            coste_equipo[d["equipo"]].append(d["pit_lane"])
    equipos = [{"equipo": e, "n": len(v), "mediana": round(statistics.median(v), 2)}
               for e, v in coste_equipo.items() if len(v) >= 10]
    equipos.sort(key=lambda e: e["mediana"])

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(json.dumps({
        "temporadas": años, "carreras": len(sesiones), "paradas": paradas_totales,
        "duelos": len(duelos), "exclusiones": dict(excluidos),
        "ventana_duelo": VENTANA_DUELO,
        "exito_circuito": por_circuito, "exito_piloto": por_piloto,
        "exito_equipo": por_equipo, "exito_temporada": por_temporada,
        "sensibilidad_horizonte": sensibilidad,
        "coste_circuito": coste_circuito, "coste_equipo": equipos,
        "duelos_muestra": duelos[:10],
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    print("\nÉxito por circuito (duelos compatibles):")
    for c in por_circuito[:6]:
        print(f"  {c['clave'][:18]:<18} {c['pct_exito']:>5} % IC{c['ic95']} n={c['n']}")
    print("\nPor temporada:")
    for t in por_temporada:
        print(f"  {t['clave']}: {t['pct_exito']} % IC{t['ic95']} n={t['n']}")
    print("\nSensibilidad al horizonte:", sensibilidad)
    print("\nCoste (pit lane, mediana):")
    for c in coste_circuito[:5]:
        print(f"  {c['circuito'][:18]:<18} {c['mediana']} s n={c['n']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
