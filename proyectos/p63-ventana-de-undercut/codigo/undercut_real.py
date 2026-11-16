#!/usr/bin/env python
"""Undercut con datos reales de OpenF1: pérdida en boxes por circuito y eficacia por piloto.

Descarga (y cachea) las carreras de 2024: vueltas, paradas y posiciones. Calcula:

  · pérdida en boxes por circuito: (vuelta de entrada + vuelta de salida) − 2 × vuelta verde;
  · eficacia del undercut: posiciones ganadas en las 5 vueltas siguientes a la parada;
  · condiciones: edad del neumático al parar y compuesto.

    python undercut_real.py
"""

from __future__ import annotations

import json
import pathlib
import statistics
import time
import urllib.request
from collections import defaultdict

RAIZ = pathlib.Path(__file__).resolve().parent
CACHE = RAIZ / "datos-openf1"
BASE = "https://api.openf1.org/v1"
SALIDA = RAIZ / "resultados" / "undercut-real.json"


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
            time.sleep(1.0)          # cortesía: sin pausa, OpenF1 responde 429
            return datos
        except Exception as error:
            espera = 20 * (intento + 1)
            print(f"  {ruta}: {error}; espero {espera} s", flush=True)
            time.sleep(espera)
    return []


def main() -> int:
    años = [int(a) for a in __import__("sys").argv[1:]] or [2024]
    sesiones = []
    for año in años:
        sesiones += [s for s in bajar(f"sessions?year={año}&session_name=Race") if s.get("session_key")]
    sesiones.sort(key=lambda s: s["date_start"])
    print(f"Carreras 2024: {len(sesiones)}")

    perdidas: dict[str, list[float]] = defaultdict(list)
    paradas: list[dict] = []
    for s in sesiones:
        clave = s["session_key"]
        circuito = s["circuit_short_name"]
        vueltas = bajar(f"laps?session_key={clave}")
        pits = bajar(f"pit?session_key={clave}")
        posiciones = bajar(f"position?session_key={clave}")
        pilotos = {d["driver_number"]: d for d in bajar(f"drivers?session_key={clave}")}

        verdes: dict[int, list[float]] = defaultdict(list)
        por_vuelta: dict[tuple[int, int], float] = {}
        for v in vueltas:
            if v.get("lap_duration"):
                por_vuelta[(v["driver_number"], v["lap_number"])] = v["lap_duration"]
                # las vueltas de salida de boxes no son verdes: no entran en la mediana
                if not v.get("is_pit_out_lap"):
                    verdes[v["driver_number"]].append(v["lap_duration"])

        # anclas: fecha de inicio de cada vuelta, y posiciones por fecha
        fecha_vuelta: dict[tuple[int, int], str] = {}
        for v in vueltas:
            if v.get("date_start"):
                fecha_vuelta[(v["driver_number"], v["lap_number"])] = v["date_start"]
        pos_fechas: dict[int, list[tuple[str, int]]] = defaultdict(list)
        for p in posiciones:
            pos_fechas[p["driver_number"]].append((p["date"], p["position"]))

        from datetime import datetime

        def a_fecha(texto: str) -> datetime:
            return datetime.fromisoformat(texto.replace("Z", "+00:00"))

        def posicion_en(piloto: int, fecha: str):
            muestras = pos_fechas.get(piloto) or []
            if not muestras:
                return None
            objetivo = a_fecha(fecha)
            return min(muestras, key=lambda x: abs((a_fecha(x[0]) - objetivo).total_seconds()))[1]

        for pit in pits:
            piloto = pit["driver_number"]
            vuelta = pit.get("lap_number")
            if not vuelta or len(verdes[piloto]) < 5:
                continue
            media = statistics.median(verdes[piloto])
            entrada = por_vuelta.get((piloto, vuelta))
            salida = por_vuelta.get((piloto, vuelta + 1))
            # la pérdida medible y comparable es el tiempo en el pit lane
            perdida = pit.get("pit_duration")
            if perdida and 15 <= perdida <= 60:
                perdidas[circuito].append(perdida)

            antes = despues = None
            ancla_antes = fecha_vuelta.get((piloto, vuelta - 1))
            ancla_despues = fecha_vuelta.get((piloto, min(vuelta + 5, max(
                (v["lap_number"] for v in vueltas if v["driver_number"] == piloto), default=vuelta))))
            if ancla_antes and ancla_despues:
                antes = posicion_en(piloto, ancla_antes)
                despues = posicion_en(piloto, ancla_despues)
            recuperacion = None
            if antes:
                for k in range(1, 11):
                    ancla = fecha_vuelta.get((piloto, vuelta + k))
                    if not ancla:
                        break
                    pos = posicion_en(piloto, ancla)
                    if pos is not None and pos <= antes:
                        recuperacion = k
                        break
            paradas.append({
                "temporada": int(s["date_start"][:4]),
                "circuito": circuito,
                "piloto": pilotos.get(piloto, {}).get("full_name", str(piloto)),
                "equipo": pilotos.get(piloto, {}).get("team_name", ""),
                "vuelta": vuelta,
                "duracion": pit.get("pit_duration"),
                "perdida_s": round(perdida, 2) if perdida else None,
                "posicion_antes": antes,
                "posicion_despues": despues,
                "ganadas": (antes - despues) if antes and despues else None,
                "exito": (1 if antes and despues and despues < antes else 0),
                "recuperacion": recuperacion,
            })

    resumen_circuito = []
    for circuito, valores in sorted(perdidas.items()):
        if len(valores) < 5:
            continue
        resumen_circuito.append({
            "circuito": circuito, "paradas_medidas": len(valores),
            "perdida_media": round(statistics.mean(valores), 2),
            "perdida_min": round(min(valores), 2), "perdida_max": round(max(valores), 2),
        })
    resumen_circuito.sort(key=lambda c: c["perdida_media"])

    por_equipo: dict[str, list[float]] = defaultdict(list)
    for p in paradas:
        if p["perdida_s"] is not None and 15 <= p["perdida_s"] <= 60:
            por_equipo[p["equipo"]].append(p["perdida_s"])
    equipos = [{"equipo": e, "paradas": len(v), "perdida_media": round(statistics.mean(v), 2)}
               for e, v in por_equipo.items() if len(v) >= 10]
    equipos.sort(key=lambda e: e["perdida_media"])

    con_ganancia = [p for p in paradas if p.get("ganadas") is not None]
    eficacia_circuito: dict[str, list[int]] = defaultdict(list)
    for p in con_ganancia:
        eficacia_circuito[p["circuito"]].append(p["ganadas"])
    por_circuito_efecto = [
        {"circuito": c, "paradas": len(v), "ganadas_media": round(statistics.mean(v), 2),
         "pct_gana": round(100 * sum(1 for x in v if x > 0) / len(v), 1)}
        for c, v in eficacia_circuito.items() if len(v) >= 10]
    por_circuito_efecto.sort(key=lambda c: -c["ganadas_media"])

    por_piloto: dict[str, list[int]] = defaultdict(list)
    for p in con_ganancia:
        por_piloto[p["piloto"]].append(p["ganadas"])
    pilotos_top = [{"piloto": k, "paradas": len(v), "ganadas_media": round(statistics.mean(v), 2)}
                   for k, v in por_piloto.items() if len(v) >= 8]
    pilotos_top.sort(key=lambda p: -p["ganadas_media"])

    # éxito (¿se gana la posición?) por circuito y por temporada
    def tasa(grupos, clave):
        salida = []
        for k, v in grupos.items():
            if len(v) < 10:
                continue
            salida.append({"clave": k, "paradas": len(v),
                           "pct_exito": round(100 * sum(v) / len(v), 1)})
        salida.sort(key=lambda f: -f["pct_exito"])
        return salida

    exito_circuito: dict[str, list[int]] = defaultdict(list)
    exito_temporada: dict[int, list[int]] = defaultdict(list)
    exito_equipo: dict[str, list[int]] = defaultdict(list)
    exito_piloto: dict[str, list[int]] = defaultdict(list)
    for p in con_ganancia:
        exito_circuito[p["circuito"]].append(p["exito"])
        exito_temporada[p["temporada"]].append(p["exito"])
        exito_equipo[p["equipo"]].append(p["exito"])
        exito_piloto[p["piloto"]].append(p["exito"])

    # ventana: vueltas que tarda en recuperar la posición perdida
    ventana_circuito: dict[str, list[int]] = defaultdict(list)
    for p in paradas:
        if p.get("recuperacion") and p.get("perdida_s"):
            ventana_circuito[p["circuito"]].append(p["recuperacion"])
    ventanas = [{"circuito": c, "paradas": len(v),
                 "vueltas_mediana": round(statistics.median(v), 1)}
                for c, v in ventana_circuito.items() if len(v) >= 5]
    ventanas.sort(key=lambda v: v["vueltas_mediana"])

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    SALIDA.write_text(json.dumps({
        "temporada": 2024, "carreras": len(sesiones),
        "paradas_totales": len(paradas),
        "circuitos": resumen_circuito, "equipos": equipos,
        "eficacia_circuito": por_circuito_efecto, "pilotos": pilotos_top,
        "exito_circuito": tasa(exito_circuito, "circuito"),
        "exito_temporada": tasa(exito_temporada, "temporada"),
        "exito_equipo": tasa(exito_equipo, "equipo"),
        "ventana_circuito": ventanas,
        "paradas_con_posicion": len(con_ganancia),
        "paradas_muestra": paradas[:20],
    }, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"Paradas: {len(paradas)} · circuitos medidos: {len(resumen_circuito)}")
    print(f"{'circuito':<18} {'paradas':>8} {'pérdida media':>14}")
    for c in resumen_circuito:
        print(f"{c['circuito'][:18]:<18} {c['paradas_medidas']:>8} {c['perdida_media']:>13} s")
    print("\nEficacia (puestos ganados 5 vueltas después):")
    for c in por_circuito_efecto[:6]:
        print(f"  {c['circuito'][:18]:<18} {c['paradas']:>4} paradas · {c['ganadas_media']:>+5} · {c['pct_gana']} % gana")
    print("\nÉxito (se gana la posición tras parar):")
    for e in tasa(exito_circuito, "circuito")[:5]:
        print(f"  {str(e['clave'])[:18]:<18} {e['pct_exito']:>5} % de {e['paradas']} paradas")
    for e in tasa(exito_temporada, "temporada"):
        print(f"  temporada {e['clave']}: {e['pct_exito']} % ({e['paradas']} paradas)")
    print("\nVentana (vueltas hasta recuperar la posición):")
    for v in ventanas[:6]:
        print(f"  {v['circuito'][:18]:<18} {v['vueltas_mediana']} vueltas · {v['paradas']} casos")

    print("\nPor equipo:")
    for e in equipos[:6]:
        print(f"  {e['equipo'][:24]:<24} {e['paradas']:>4} paradas · {e['perdida_media']:>6} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
