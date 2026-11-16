import json
import pathlib

EXTRA = {
"P11": ("¿Cómo dejo comparables las vueltas de dos pilotos sin contar paradas ni salidas de boxes?", "Analista que empieza con telemetría", "Tabla"),
"P12": ("¿Qué pregunta se puede responder con la telemetría de una carrera en un solo panel?", "Analista que quiere publicar", "Panel"),
"P13": ("¿Cuánto pierde un piloto por parar, controlando compuesto y desgaste?", "Ingeniero de rendimiento", "Informe"),
"P14": ("¿Cuánto riesgo asume una cartera de cinco acciones frente a su índice?", "Analista de inversiones", "Informe"),
"P15": ("¿El retorno de una cartera viene del mercado o de acertar?", "Analista cuantitativo", "Informe"),
"P16": ("¿Qué recomendación de inversión se sostiene con supuestos y dos escenarios?", "Analista que asesora", "Memo"),
"P17": ("¿Cómo ingiero clasificaciones de F1 sin duplicar ni perder carreras?", "Ingeniero de datos", "Pipeline"),
"P18": ("¿Se puede predecir la clasificación sin ver la carrera?", "Científico de datos", "Modelo"),
"P19": ("¿Merece la pena adelantar la parada?", "Analista de estrategia", "Informe"),
"P20": ("¿Cómo convierto los partidos en un modelo en estrella que cuadre?", "Ingeniero de datos", "Pipeline"),
"P21": ("¿El xG explica los resultados mejor que la tabla?", "Analista de fútbol", "Informe"),
"P22": ("¿Cuánto rinde de verdad una cartera después de inflación y riesgo?", "Asesor financiero", "Informe"),
"P23": ("¿Qué fuerzas explican los goles de una liga?", "Científico de datos", "Modelo"),
"P24": ("¿Un Elo anticipa la jornada siguiente mejor que la tabla?", "Analista deportivo", "Modelo"),
"P25": ("¿El retorno viene del mercado o del estilo de la cartera?", "Analista cuantitativo", "Informe"),
"P26": ("¿Cuándo un salto de precio rompe la volatilidad normal?", "Analista de riesgo", "Informe"),
"P27": ("¿Cuándo una lectura de sensor deja de ser normal?", "Ingeniero de datos", "Pipeline"),
"P28": ("¿Qué parte del precio de la luz es ciclo y qué parte es pico?", "Analista de energía", "Informe"),
"P29": ("¿Cómo cierro ventanas de eventos que llegan tarde?", "Ingeniero de datos", "Pipeline"),
"P30": ("¿Quién abandona un programa de salud y con qué umbral se avisa?", "Científico de datos", "Modelo"),
"P31": ("¿Cómo publico una tabla de ventas con contrato y linaje?", "Ingeniero de datos", "Tabla"),
"P32": ("¿Cuánto rinde un equipo de la NBA por posesión?", "Analista deportivo", "Informe"),
"P33": ("¿Cómo comparo etapas de ciclismo con perfiles distintos?", "Analista deportivo", "Informe"),
"P34": ("¿Cuánto pesa el saque en cada punto y en cada superficie?", "Analista de tenis", "Informe"),
"P35": ("¿Cuánto se gana vectorizando el mismo análisis?", "Analista que empieza con NumPy", "Cuaderno"),
"P36": ("¿Cómo limpio y agrego sin perder filas?", "Analista que empieza con pandas", "Cuaderno"),
"P37": ("¿Cómo monto un modelo que no se autoengañe?", "Científico de datos", "Modelo"),
"P38": ("¿Qué umbral uso cuando solo el 2 % es fraude?", "Científico de datos", "Modelo"),
"P39": ("¿Dónde se cae el usuario en el embudo?", "Analista de producto", "Informe"),
"P40": ("¿Cómo decido un A/B test sin mirar antes de tiempo?", "Analista de producto", "Informe"),
"P41": ("¿Cómo limpio a escala sin aceptar datos que no cumplen?", "Ingeniero de datos", "Pipeline"),
"P42": ("¿Cómo repito una ingesta sin duplicar filas?", "Ingeniero de datos", "Pipeline"),
"P43": ("¿Bolsa de palabras o embeddings para clasificar reseñas?", "Científico de datos", "Modelo"),
"P44": ("¿Cómo funciona un LLM por dentro?", "Curioso de IA", "Cuaderno"),
"P45": ("¿Cómo respondo preguntas con el propio temario?", "Ingeniero de IA", "Pipeline"),
"P46": ("¿Cómo hago que un agente decida cuándo usar una herramienta?", "Ingeniero de IA", "Cuaderno"),
"P47": ("¿Cómo ejecuto un DAG con reintentos y auditoría?", "Ingeniero de datos", "Pipeline"),
"P48": ("¿Cómo clasifico imágenes de 8×8 sin red neuronal?", "Científico de datos", "Modelo"),
"P49": ("¿Cómo comparo una empresa con su sector?", "Analista financiero", "Informe"),
"P50": ("¿Cómo cuadro tres estados financieros con escenarios?", "Analista financiero", "Modelo"),
"P51": ("¿Cuánto vale una empresa por DCF y comparables?", "Analista financiero", "Informe"),
"P52": ("¿Cómo estimo la probabilidad de impago de un cliente?", "Analista de riesgo", "Modelo"),
"P53": ("¿Cómo se comporta una cartera frente a su índice?", "Gestor de cartera", "Panel"),
"P54": ("¿Cuánto se separan 100.000 tiradas del valor esperado?", "Quien empieza con simulación", "Cuaderno"),
"P55": ("¿Qué fracción de la banca conviene apostar?", "Quien simula apuestas", "Cuaderno"),
"P56": ("¿Un cruce de medias sobrevive a comisiones y lookahead?", "Analista cuantitativo", "Informe"),
"P57": ("¿Cuánto vale una opción: fórmula o Monte Carlo?", "Analista cuantitativo", "Cuaderno"),
"P58": ("¿Cómo vibra una membrana y cómo se calcula?", "Curioso de física computacional", "Cuaderno"),
"P59": ("¿Qué aprende una red de una sola capa?", "Científico de datos", "Cuaderno"),
"P60": ("¿Cuánto suaviza el ancho de banda y qué se pierde?", "Analista", "Cuaderno"),
"P61": ("¿Dónde pongo el umbral si los datos están desbalanceados?", "Científico de datos", "Modelo"),
"P62": ("¿Quién frena antes en la misma curva?", "Analista de telemetría", "Informe"),
"P63": ("¿Cuánto dura la ventana de undercut?", "Ingeniero de estrategia", "Informe"),
"P64": ("¿Quién gana el torneo? Diez mil simulaciones", "Analista deportivo", "Simulación"),
"P65": ("¿Cómo evito publicar un modelo que ha empeorado?", "Ingeniero de IA", "Pipeline"),
"P66": ("¿Dónde se va el dinero de la factura de la luz?", "Cualquier hogar", "Informe"),
"P67": ("¿Dónde se cae el usuario en la activación?", "Analista de producto", "Informe"),
"P68": ("¿Qué pasa con el precio si un día no hay viento?", "Analista de energía", "Informe"),
"P69": ("¿Qué hace que un partido se caliente?", "Analista de fútbol", "Modelo"),
"P70": ("¿El saque lo es todo en tenis?", "Analista de tenis", "Informe"),
"P71": ("¿Cómo aviso de una deriva antes de que sea un fallo?", "Ingeniero de datos", "Pipeline"),
"P72": ("¿De qué depende la caja de una tienda?", "Analista de retail", "Informe"),
"P73": ("¿Cuánto cuesta bloquear de más?", "Analista de riesgo", "Informe"),
}

ruta = pathlib.Path(r"F:/Proyectos/ProyectoServidor/aprender/sitio/proyectos.js")
texto = ruta.read_text(encoding="utf-8")
if "PROYECTOS_EXTRA" not in texto:
    lineas = [
        "",
        "// Una línea de negocio, un destinatario y un tipo de resultado por proyecto.",
        "// Escrito a mano para que la tarjeta diga qué se pregunta antes de abrir la ficha.",
        "window.PROYECTOS_EXTRA = {",
    ]
    for clave, (pregunta, destinatario, resultado) in EXTRA.items():
        valor = json.dumps({"pregunta": pregunta, "destinatario": destinatario, "resultado": resultado}, ensure_ascii=False)
        lineas.append(f"  {clave}: {valor},")
    lineas.append("};")
    ruta.write_text(texto.rstrip() + "\n" + "\n".join(lineas) + "\n", encoding="utf-8")
print("entradas:", len(EXTRA))
