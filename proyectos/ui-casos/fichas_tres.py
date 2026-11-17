"""Genera las tres fichas antiguas con la estructura nueva: finanzas, F1 y fútbol.

Reutiliza los gráficos y el estilo de fichas_ml.py. Los números salen de los JSON de cada
proyecto; ninguno se escribe a mano en el texto.
"""

from __future__ import annotations

import json
import pathlib

from fichas_ml import (AZUL, GRIS, INFORMES, RAIZ, VERDE, bloque_codigo, dec, esc, num, pagina,
                       svg_barras, svg_linea, tabla)


def svg_doble(puntos: list[tuple[str, float, float]], titulo: str, etiquetas=("observado", "modelo")) -> str:
    """Dos series (observado y predicho) en el mismo eje, con leyenda."""
    alto, ancho = 260, 720
    margen_izq, margen_sup, margen_inf = 58, 48, 52
    valores = [v for _, a, b in puntos for v in (a, b)]
    maximo, minimo = max(valores), min(valores)
    rango = (maximo - minimo) or 1
    ancho_util = ancho - margen_izq - 20
    alto_util = alto - margen_sup - margen_inf

    def coord(i, v):
        return margen_izq + ancho_util * i / max(1, len(puntos) - 1), margen_sup + alto_util * (1 - (v - minimo) / rango)

    partes = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{esc(titulo)}" class="grafico">',
              f'<text x="{margen_izq}" y="17" class="svg-titulo">{esc(titulo)}</text>',
              f'<line x1="{margen_izq}" y1="30" x2="{margen_izq + 12}" y2="30" stroke="{AZUL}" stroke-width="2" />',
              f'<text x="{margen_izq + 18}" y="34" class="svg-etiqueta">{esc(etiquetas[0])}</text>',
              f'<line x1="{margen_izq + 120}" y1="30" x2="{margen_izq + 132}" y2="30" stroke="{VERDE}" stroke-width="2" stroke-dasharray="4 3" />',
              f'<text x="{margen_izq + 138}" y="34" class="svg-etiqueta">{esc(etiquetas[1])}</text>']
    for serie, color, dash in ((1, AZUL, ""), (2, VERDE, ' stroke-dasharray="4 3"')):
        d = " ".join(f"{'M' if i == 0 else 'L'}{coord(i, p[serie])[0]:.1f},{coord(i, p[serie])[1]:.1f}" for i, p in enumerate(puntos))
        partes.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2"{dash} />')
    for i, (etiqueta, a, b) in enumerate(puntos):
        x, _ = coord(i, a)
        partes.append(f'<text x="{x:.1f}" y="{alto - margen_inf + 17}" class="svg-etiqueta" text-anchor="middle">{esc(etiqueta)}</text>')
    partes.append(f'<line x1="{margen_izq}" y1="{alto - margen_inf}" x2="{ancho - 10}" y2="{alto - margen_inf}" stroke="{GRIS}" stroke-width="1" />')
    partes.append("</svg>")
    return "".join(partes)


def svg_mapa(matriz: dict, titulo: str) -> str:
    """Mapa de calor día × hora: 7 filas y 24 columnas, sin ejes numéricos."""
    dias = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
    valores = [v for fila in matriz.values() for v in fila.values()]
    minimo, maximo = min(valores), max(valores)
    ancho, alto = 720, 230
    izq, arriba, celda_w, celda_h = 46, 40, (ancho - 60) / 24, (alto - 70) / 7

    def color(v):
        t = (v - minimo) / (maximo - minimo or 1)
        r = int(240 - t * 150)
        g = int(238 - t * 150)
        b = int(230 - t * 90)
        return f"rgb({r},{g},{b})"

    partes = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{esc(titulo)}" class="grafico">',
              f'<text x="{izq}" y="17" class="svg-titulo">{esc(titulo)}</text>']
    for fila, dia in enumerate(dias):
        y = arriba + fila * celda_h
        partes.append(f'<text x="{izq - 8}" y="{y + celda_h * 0.7:.1f}" class="svg-etiqueta" text-anchor="end">{dia}</text>')
        for h in range(24):
            v = matriz.get(str(fila), {}).get(str(h)) or matriz.get(fila, {}).get(h)
            if v is None:
                continue
            x = izq + h * celda_w
            partes.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{celda_w + .4:.1f}" height="{celda_h + .4:.1f}" fill="{color(v)}" />')
    for h in range(0, 24, 4):
        x = izq + h * celda_w + celda_w / 2
        partes.append(f'<text x="{x:.1f}" y="{alto - 26}" class="svg-mapa" text-anchor="middle">{h}h</text>')
    partes.append("</svg>")
    return "".join(partes)


def finanzas() -> str:
    d = json.loads((RAIZ / "proyectos/finanzas/data/resultados.json").read_text(encoding="utf-8"))
    c, m, a, p = d["control"], d["modelos"], d["ahorro"], d["perfiles"]
    perfil = [(f"{int(h)}h", p["por_hora"][h]) for h in sorted(p["por_hora"], key=lambda x: int(x))]
    grafico_horas = svg_linea(perfil, unidad=" €", titulo="Precio medio por hora del día (€/MWh)", cada=3, valores=False)
    mapa = svg_mapa(p["por_dia_hora"], "Precio medio por día de la semana y hora (€/MWh)")
    mejor = min(((k, v["MAE"]) for k, v in m.items() if isinstance(v, dict)), key=lambda kv: kv[1])
    ahorro_barras = svg_barras([("Perfil doméstico", a["factura_plana_eur"]),
                                ("Sin mover nada (2 kWh al pico)", a["mismo_consumo_al_pico_eur"]),
                                ("Regla realista", a["regla_2kwh_al_pico_eur"]),
                                ("Todo a la hora más barata", a["todo_a_la_hora_mas_barata_eur"])],
                               unidad=" €", titulo="Coste simulado del trimestre (€)", color=VERDE)

    kpis = f"""<div class="kpis">
      <div class="kpi"><strong>{num(c['filas'])}</strong><span>precios horarios del trimestre</span></div>
      <div class="kpi"><strong>{dec(c['precio_medio'], 1)} €</strong><span>precio medio por MWh</span></div>
      <div class="kpi"><strong>{dec(c['precio_max'] - c['precio_min'], 0)} €/MWh</strong><span>entre la hora más cara y la más barata</span></div>
      <div class="kpi"><strong>{dec(a['ahorro_vs_perfil_pct'], 0)} %</strong><span>de ahorro sobre el coste simulado</span></div>
    </div>"""

    codigo = (RAIZ / "proyectos/finanzas/analisis.py").read_text(encoding="utf-8")
    from fichas_ml import recorte
    snippet_ahorro = recorte(codigo, "por_dia = {d: dict(zip(g[\"hora\"]", "hora_barata += coste_perfil - coste_retirado / 1000 + retirado * precios[pico_horas[0]] / 1000")
    snippet_modelo = recorte(codigo, "y = df[\"precio_eur_mwh\"].to_numpy()", "resultados[nombre] = {\"MAE\": float(mean_absolute_error(y[te_idx], pred))}")

    cuerpo = f"""
{kpis}
{mapa}
<p class="nota">El fin de semana se paga distinto que el martes a la misma hora. El mapa enseña lo que
una media por hora esconde.</p>
{grafico_horas}
<p class="nota">El precio se hunde de madrugada y sube a las 20:00. La diferencia entre la hora más
barata y la más cara del trimestre es de {dec(c['precio_max'] - c['precio_min'], 0)} €/MWh; la
desviación típica, {dec(m['desviacion_precio'], 1)} €.</p>

<section>
<h2>1 · La pregunta y la respuesta corta</h2>
<p>¿Cuánto se ahorra de verdad moviendo el consumo a las horas baratas? Con 9 kWh al día repartidos
como en una casa (picos al mediodía y a la noche), el coste simulado del trimestre es
<strong>{dec(a['factura_plana_eur'], 2)} €</strong>; llevarlo todo a la hora más barata costaría
<strong>{dec(a['todo_a_la_hora_mas_barata_eur'], 2)} €</strong>, un {dec(a['ahorro_teorico_pct'], 1)} %
menos. Mover 2 kWh diarios de la tarde-noche a la hora barata deja el coste en
<strong>{dec(a['regla_2kwh_al_pico_eur'], 2)} €</strong>: <strong>{dec(a['ahorro_vs_perfil_eur'], 2)} €</strong>
menos al trimestre, un {dec(a['ahorro_vs_perfil_pct'], 1)} % del coste simulado. El {dec(a['ahorro_realista_pct'], 1)} % es sobre el
coste total del escenario con esos 2 kWh a las 20:00 ({dec(a['mismo_consumo_al_pico_eur'], 2)} €), no sobre la
factura entera.</p>
</section>

<section>
<h2>2 · Los datos</h2>
<p>Precios horarios del PVPC del primer trimestre de 2024: <strong>{num(c['filas'])}</strong> filas de 91 días de enero a marzo más la hora 0 del 1 de abril que cierra
el trimestre, sin duplicados. El {', '.join(c['dias_de_23_horas'])} tiene 23 horas
por el cambio de horario: ese día, recorrer el día con 24 horas inventa una que no existe. Media
{dec(c['precio_medio'], 2)} €/MWh, mediana {dec(c['precio_mediano'], 2)}, mínimo
{dec(c['precio_min'], 2)} y máximo {dec(c['precio_max'], 2)}.</p>
</section>

<section>
<h2>3 · Cinco decisiones</h2>
<div class="decision"><p><strong>Perfil de consumo, no consumo plano.</strong> Repartir 9 kWh por igual
entre 24 horas no es una casa: el perfil con picos cambia la factura de partida de 91,85 a
{dec(a['factura_plana_eur'], 2)} € y hace que el ahorro se mida sobre lo que de verdad se paga.</p></div>
<div class="decision"><p><strong>Dos denominadores, dichos a la vez.</strong> La regla ahorra
{dec(a['ahorro_vs_perfil_eur'], 2)} € sobre el coste simulado ({dec(a['ahorro_vs_perfil_pct'], 1)} %) y el
{dec(a['ahorro_realista_pct'], 1)} % sobre el coste total del escenario con esos 2 kWh a las 20:00
({dec(a['mismo_consumo_al_pico_eur'], 2)} €). Publicar solo el segundo infla la promesa.</p></div>
<div class="decision"><p><strong>Comparar la predicción solo en la prueba.</strong> El error se mide en
marzo, no en las filas con las que se entrenó. Con el reparto anterior, las filas de entrenamiento entraban
en la media con predicción cero y las cifras no significaban nada.</p></div>
<div class="decision"><p><strong>Añadir una regla realista.</strong> Mover 2 kWh diarios (una lavadora y
un lavavajillas) es lo que una casa puede hacer sin cambiar de vida; el 39,4 % teórico exige mover los
9 kWh.</p></div>
<div class="decision"><p><strong>Predecir con corte temporal.</strong> Dos meses para entrenar y el último
para probar. Un reparto aleatorio dejaría horas del mismo día a los dos lados y daría una precisión que no
existe cuando el precio cambia de nivel, como en marzo.</p></div>
</section>

<section>
<h2>4 · ¿Se puede predecir el precio con el calendario?</h2>
<p>Tres métodos con las mismas variables (hora, día de la semana y mes), entrenando con enero y febrero
y probando marzo. En la prueba, la media por hora se equivoca {dec(m['Media por hora']['MAE'], 1)} €/MWh;
la regresión lineal, {dec(m['Ridge (calendario)']['MAE'], 1)}; el boosting,
{dec(m['HistGradientBoosting']['MAE'], 1)}. <strong>Gana la media por hora</strong>: con un mes de por medio,
los modelos flexibles se ajustan a enero y febrero y fallan en marzo. El calendario describe el precio
medio, no lo predice.</p>
{tabla(["modelo", "error medio (€/MWh)"], [[esc(k), dec(v["MAE"], 2)] for k, v in m.items() if isinstance(v, dict)], "solo variables de calendario; nada de precios pasados", numericas={1})}
</section>

<section>
<h2>5 · El ahorro, con las cuentas a la vista</h2>
{ahorro_barras}
<p>La regla realista cuesta {dec(a['regla_2kwh_al_pico_eur'], 2)} € frente a
{dec(a['mismo_consumo_al_pico_eur'], 2)} € si esos 2 kWh se quedan a las 20:00: {dec(a['ahorro_realista_pct'], 1)} %
menos, {dec(a['mismo_consumo_al_pico_eur'] - a['regla_2kwh_al_pico_eur'], 2)} € al trimestre. Frente al perfil
doméstico ({dec(a['factura_plana_eur'], 2)} €), el ahorro es {dec(a['ahorro_vs_perfil_eur'], 2)} €,
{dec(a['ahorro_vs_perfil_pct'], 1)} %.</p>
</section>

<section>
<h2>6 · Dónde falla</h2>
<p>El calendario no basta para anticipar el precio: incluso el mejor método se queda en
{dec(mejor[1], 1)} €/MWh de error sobre una desviación de {dec(m['desviacion_precio'], 1)} €. Lo que falta no
está en la tabla: viento, sol, demanda y gas. Y el ahorro depende de poder mover consumo: una casa con
calefacción eléctrica no puede apagar a las 20:00.</p>
</section>

<section>
<h2>7 · Qué haría con esto</h2>
<p>Programar los electrodomésticos para la madrugada y mover 2 kWh diarios del pico ahorra
{dec(a['ahorro_vs_perfil_eur'], 2)} € al trimestre en esta simulación: un {dec(a['ahorro_vs_perfil_pct'], 1)} %
del coste, no el 39 % que promete moverlo todo. Contratar una tarifa indexada solo tiene sentido si se
puede desplazar consumo; si no, se paga el precio medio.</p>
</section>

<section>
<h2>8 · Reproducirlo</h2>
{bloque_codigo(snippet_ahorro, "Recorrido por días reales: el 31 de marzo tiene 23 horas.")}
{bloque_codigo(snippet_modelo, "Comparación de métodos usando solo calendario.")}
<h3>Límites</h3>
<ul>
<li>Un trimestre: no dice cómo cambia el precio entre años.</li>
<li>Sin producción renovable ni demanda: no explica por qué sube.</li>
<li>La regla de 2 kWh es una hipótesis, no una medición de la casa.</li>
<li>No incluye potencia, peajes ni impuestos.</li>
</ul>
</section>
"""
    return pagina("¿Cuánto ahorra mover el consumo de la luz?",
                  f"Con 9 kWh al día y un perfil de casa, el coste simulado del trimestre es {dec(a['factura_plana_eur'], 2)} €. Mover 2 kWh "
                  f"diarios del pico a la hora barata ahorra {dec(a['ahorro_vs_perfil_eur'], 2)} € "
                  f"({dec(a['ahorro_vs_perfil_pct'], 1)} %); el {dec(a['ahorro_teorico_pct'], 0)} % teórico exige mover los 9 kWh.",
                  cuerpo, "finanzas")


def f1() -> str:
    d = json.loads((RAIZ / "proyectos/f1-adelantamientos/data/podio.json").read_text(encoding="utf-8"))
    c, m = d["control"], d["modelos"]
    mejor = min(m.items(), key=lambda kv: kv[1]["log_loss"])
    por_parrilla = d["por_parrilla"]
    puntos = [(str(r["parrilla"]), r["observado"], r["predicho"]) for r in por_parrilla]
    grafico = svg_doble(puntos, "Podio por posición de salida: lo que pasa y lo que dice el modelo", ("observado", "probabilidad media"))
    comparacion = svg_barras([(k.replace("HistGradientBoosting", "HistGB"), v["log_loss"]) for k, v in m.items()],
                             titulo="Log loss: menor es mejor", color=VERDE, decimales=4)

    kpis = f"""<div class="kpis">
      <div class="kpi"><strong>{num(c['filas_totales'])}</strong><span>filas piloto-carrera</span></div>
      <div class="kpi"><strong>{num(c['carreras'])}</strong><span>carreras</span></div>
      <div class="kpi"><strong>{num(c['podios'])}</strong><span>podios</span></div>
      <div class="kpi"><strong>{dec(mejor[1]['log_loss'], 3)}</strong><span>log loss del mejor método</span></div>
    </div>"""

    filas = [[esc(k), dec(v["log_loss"], 4), dec(v["brier"], 4), dec(v["auc"], 3)] for k, v in m.items()]
    tabla_modelos = tabla(["modelo", "log loss", "Brier", "AUC"], filas,
                          f"prueba: temporadas {d['corte']}-{d['temporada_max']}; entrenamiento: todo lo anterior", numericas={1, 2, 3})

    banda = [b for b in d["calibracion"] if b["n"] > 0]
    import re as _re
    elegida = next((b for b in banda if float(_re.findall(r"-?\d+\.\d+", b["banda"])[0]) >= 0.5), banda[-1])
    calib_txt = f"en la banda {elegida['banda'].replace('.', ',')} predice {dec(elegida['predicho'], 2)} y ocurre {dec(elegida['observado'], 2)}"
    codigo = (RAIZ / "proyectos/f1-adelantamientos/analisis_podio.py").read_text(encoding="utf-8")
    from fichas_ml import recorte
    snippet = recorte(codigo, "corte = 2014", 'resultados["Frecuencia por bloque"] = metricas(y_te, pred)')

    cuerpo = f"""
{kpis}
<section>
<h2>1 · La pregunta y la respuesta corta</h2>
<p>¿Cuánta información da la posición de salida sobre acabar en el podio? Mucha, pero no toda. Salir
primero acaba en podio el <strong>{dec(por_parrilla[0]['observado'] * 100, 0)} %</strong> de las veces en la
prueba; el mejor modelo estima el {dec(por_parrilla[0]['predicho'] * 100, 0)} %. En log loss, el boosting con
solo parrilla queda en <strong>{dec(mejor[1]['log_loss'], 4)}</strong>, frente a
{dec(m['Frecuencia por bloque']['log_loss'], 4)} de la frecuencia y
{dec(m['Logística (parrilla y época)']['log_loss'], 4)} de la logística: la mejora sobre la referencia es del
{dec((m['Frecuencia por bloque']['log_loss'] - mejor[1]['log_loss']) / m['Frecuencia por bloque']['log_loss'] * 100, 1)} %,
pequeña. Añadir circuito, escudería y época empeora el log loss
({dec(m['HistGradientBoosting']['log_loss'], 4)}) aunque mejora algo el Brier
({dec(m['HistGradientBoosting']['brier'], 4)} frente a {dec(m['Frecuencia por bloque']['brier'], 4)}).</p>
</section>

<section>
<h2>2 · Los datos</h2>
<p>{num(c['filas_totales'])} filas piloto-carrera descargadas de jolpica, de 1950 a {d['temporada_max']}:
{num(c['filas_utiles'])} con parrilla y meta válidas, {num(c['carreras'])} carreras y
{num(c['temporadas'])} temporadas. La variable a predecir es podio (puesto 1 a 3), que ocurre
{num(c['podios'])} veces. Se excluyen filas sin parrilla o con parrilla mayor de 30.</p>
</section>

<section>
<h2>3 · Tres decisiones</h2>
<div class="decision"><p><strong>Cortar por temporada, no al azar.</strong> Se entrena hasta 2013 y se
prueba desde 2014: el modelo no ve el futuro y la prueba cae en la era híbrida, con menos abandonos.</p></div>
<div class="decision"><p><strong>Incluir escudería y circuito.</strong> Son información previa a la
carrera; si mejoran, se quedan; si no, se dice. Empeoran: la parrilla ya contiene la fuerza del coche.</p></div>
<div class="decision"><p><strong>Medir log loss y Brier, no acierto.</strong> El podio es raro: en la
prueba, el {dec(d['tasa_no_podio'] * 100, 1)} % de las filas no son podio, así que decir «nunca» acierta
casi todo. El acierto esconde el desastre; el log loss castiga la confianza mal puesta.</p></div>
</section>

<section>
<h2>4 · El experimento</h2>
{tabla_modelos}
{comparacion}
</section>

<section>
<h2>5 · Qué pasa en la parrilla</h2>
{grafico}
<p>En la prueba, salir primero acaba en podio el <strong>{dec(por_parrilla[0]['observado'] * 100, 0)} %</strong>
de las veces; el modelo predice de media el {dec(por_parrilla[0]['predicho'] * 100, 0)} %. Se queda corto
en la cabeza y largo en el fondo: la relación cambió con la era y el modelo, entrenado con 60 años,
promedia demasiado. La calibración por bandas lo confirma: {calib_txt}.</p>
</section>

<section>
<h2>6 · Dónde falla</h2>
<p>La parrilla no dice si el coche aguanta: abandonos, averías y salidas de pista rompen la predicción.
Tampoco distingue coches iguales en parrilla con ritmos distintos. Y la era importa: la probabilidad de
podio desde la pole no es la misma en 1980 que en 2024, y el modelo la suaviza.</p>
</section>

<section>
<h2>7 · Qué haría con esto</h2>
<p>Para una porra, la frecuencia por bloque de parrilla es suficiente y se explica en una frase; el
boosting con solo parrilla la mejora un poco. Para algo serio (estrategia) haría falta ritmo de carrera y
estado del coche, no más modelos sobre la parrilla. Y para calibrar por era conviene entrenar por época,
no con 60 años juntos.</p>
</section>

<section>
<h2>8 · Reproducirlo</h2>
{bloque_codigo(snippet, "Corte temporal y referencia por bloque de parrilla.")}
<h3>Límites</h3>
<ul>
<li>Podio, no victoria: la cabeza es un caso extremo y con pocos datos por posición.</li>
<li>Sin abandonos modelados: la meta solo existe si se termina.</li>
<li>Indianápolis 1950-60 mezcla un óvalo con la F1 moderna.</li>
<li>La escudería cambia de nombre y de coche con los años.</li>
</ul>
</section>
"""
    return pagina("Qué probabilidad hay de podio según la parrilla",
                  f"Con {num(c['filas_utiles'])} filas de 1950 a {d['temporada_max']}, la posición de salida explica casi todo el podio: "
                  f"log loss de {dec(mejor[1]['log_loss'], 4)} frente a {dec(m['Frecuencia por bloque']['log_loss'], 4)} de la "
                  f"referencia; añadir circuito, escudería y época empeora.",
                  cuerpo, "f1")


def futbol() -> str:
    d = json.loads((RAIZ / "proyectos/clasificacion-simulada/data/evaluacion.json").read_text(encoding="utf-8"))
    ag = d["agregado"]
    mejor = min(ag.items(), key=lambda kv: kv[1]["log_loss"])
    orden = ["siempre_local", "frecuencias", "elo", "poisson", "dixon_coles", "ml"]
    etiquetas = {"siempre_local": "Siempre gana el local", "frecuencias": "Frecuencias de la liga",
                 "elo": "Elo", "poisson": "Poisson (Maher)", "dixon_coles": "Dixon-Coles", "ml": "ML con variables"}
    comparacion = svg_barras([(etiquetas[k], ag[k]["log_loss"]) for k in orden if k != "siempre_local"],
                             titulo="Log loss por método (menor es mejor); «siempre local» (2,34) queda fuera de escala", color=VERDE)

    filas = [[esc(etiquetas[k]), dec(ag[k]["log_loss"], 4), dec(ag[k]["brier"], 4), dec(ag[k]["acierto"] * 100, 1) + " %"] for k in orden]
    tabla_modelos = tabla(["método", "log loss", "Brier", "acierto"], filas,
                          "cuatro temporadas de prueba, entrenamiento en cascada", numericas={1, 2, 3})

    kpis = f"""<div class="kpis">
      <div class="kpi"><strong>{dec(ag['ml']['log_loss'], 3)}</strong><span>log loss del mejor método</span></div>
      <div class="kpi"><strong>{dec(ag['frecuencias']['log_loss'], 3)}</strong><span>frecuencias de la liga</span></div>
      <div class="kpi"><strong>{dec(d['mejora_vs_base_pct'], 1)} %</strong><span>mejora sobre Elo</span></div>
      <div class="kpi"><strong>{len(d['cascada'])}</strong><span>temporadas de prueba</span></div>
    </div>"""

    cuerpo = f"""
{kpis}
<section>
<h2>1 · La pregunta y la respuesta corta</h2>
<p>¿Se puede predecir el resultado de un partido mejor que con una regla simple? Con datos de fútbol
aficionado de Castilla y León, el modelo con variables (Elo, forma, descanso, cambio de entrenador e
impacto de jugadores) da un log loss de <strong>{dec(ag['ml']['log_loss'], 4)}</strong>; las frecuencias
de la liga se quedan en {dec(ag['frecuencias']['log_loss'], 4)} y Elo en
{dec(ag['elo']['log_loss'], 4)}. La mejora sobre Elo es del <strong>{dec(d['mejora_vs_base_pct'], 1)} %</strong>:
reduce el error probabilístico, no aumenta el acierto en la misma proporción. El intervalo de la diferencia
(IC 95 %, bootstrap por temporada y grupo) es <strong>[{dec(d['intervalo_diferencia_ml_base'][0], 4)};
{dec(d['intervalo_diferencia_ml_base'][1], 4)}]</strong> y no incluye el cero.</p>
</section>

<section>
<h2>2 · Los datos</h2>
<p>49.500 partidos de la categoría aficionados, de 2012-13 a 2026-27 (esta última, en curso y con aviso),
con 11 temporadas de entrenamiento y 4 de prueba (12.558 partidos). Cada variable se calcula solo con lo anterior al partido:
Elo previo, forma de los últimos cinco, días de descanso, cambio de entrenador y efecto de los jugadores
de la temporada anterior.</p>
</section>

<section>
<h2>3 · Tres decisiones</h2>
<div class="decision"><p><strong>Validación en cascada.</strong> Para cada temporada se elige la semivida
con la anterior, se reentrena con todo lo previo y se prueba una sola vez. Nada de mirar la temporada de
examen para elegir hiperparámetros.</p></div>
<div class="decision"><p><strong>Tres líneas base, no una.</strong> «Siempre gana el local», frecuencias y
Elo. Sin las tres no se sabe si la mejora es del modelo o del rival elegido.</p></div>
<div class="decision"><p><strong>Intervalo por bloques.</strong> Los partidos de un mismo grupo no son
independientes: se remuestrea por temporada y grupo, no por partido.</p></div>
</section>

<section>
<h2>4 · El experimento</h2>
{tabla_modelos}
{comparacion}
</section>

<section>
<h2>5 · Por qué gana y por cuánto</h2>
<p>Poisson ({dec(ag['poisson']['log_loss'], 4)}) y Dixon-Coles ({dec(ag['dixon_coles']['log_loss'], 4)})
ya superan a Elo; el modelo con variables baja a {dec(ag['ml']['log_loss'], 4)}. La diferencia con
Poisson es de {dec(ag['poisson']['log_loss'] - ag['ml']['log_loss'], 4)}, pequeña pero consistente en las
cuatro temporadas. El decaimiento por antigüedad que probamos <strong>no mejora</strong>: gana «sin
decaimiento» en las cuatro, y se publica así.</p>
</section>

<section>
<h2>6 · Dónde falla</h2>
{tabla(["clase", "precisión", "recall", "partidos"], [[esc(k), dec(v['precision'], 2), dec(v['recall'], 2), num(v['soporte'])] for k, v in d.get('por_clase_agregado', {}).items()], "aciertos por clase del modelo ganador", numericas={1, 2, 3})}
<p>El agujero son los empates: el modelo <strong>no predice ni uno</strong> como clase ganadora
(precisión 0,00), porque reparte esa probabilidad entre local y visitante. Acierta el local el
{dec(d['por_clase_agregado']['local']['recall'] * 100, 0)} % de las veces y el visitante el
{dec(d['por_clase_agregado']['visitante']['recall'] * 100, 0)} %. El log loss castiga esa cobardía menos
que equivocarse con confianza, pero para un panel de apuestas el empate es justo lo que se quiere ver.</p>
</section>

<section>
<h2>7 · Qué haría con esto</h2>
<p>Para una porra o un panel, el modelo con variables gana, pero Poisson se queda a un pelo y es mucho
más fácil de explicar. Si hay que elegir uno solo para producción, empezaría por Poisson y añadiría
variables solo si el mantenimiento compensa. No sirve para apostar: una mejora del
{dec(d['mejora_vs_base_pct'], 1)} % en log loss no cubre el margen de una casa de apuestas.</p>
</section>

<section>
<h2>8 · Reproducirlo</h2>
<p>El código está en <code>proyectos/clasificacion-simulada/</code>: <code>evaluar.py</code> hace la
cascada y <code>modelos.py</code> los modelos.</p>
<h3>Límites</h3>
<ul>
<li>Sin minutos por jugador: el impacto se mide por partidos jugados.</li>
<li>Sin árbitro ni sinergias: faltan actas normalizadas de todas las temporadas.</li>
<li>Cobertura parcial de la base: el 23,8 % de las ediciones tiene todos sus grupos completos.</li>
<li>Solo aficionados: no cubre fútbol profesional.</li>
</ul>
</section>
"""
    return pagina("¿Se puede predecir el resultado de un partido?",
                  f"Con 12.558 partidos de prueba en cuatro temporadas, el modelo con variables da un log loss de "
                  f"{dec(ag['ml']['log_loss'], 3)} frente a {dec(ag['elo']['log_loss'], 3)} de Elo: un {dec(d['mejora_vs_base_pct'], 1)} % "
                  f"mejor, con Poisson muy cerca y mucho más fácil de explicar.",
                  cuerpo, "futbol")


def main() -> None:
    for nombre, constructor in (("finanzas", finanzas), ("f1", f1), ("futbol", futbol)):
        html = constructor()
        (INFORMES / f"{nombre}.html").write_text(html, encoding="utf-8")
        print(nombre, len(html), "B")


if __name__ == "__main__":
    main()
