# Texto de aprendizaje para la página de finanzas

Borrador escrito por la coordinación el 15/11/2026 a partir del contenido real de
`aprender/web/casos/finanzas.html`. **Para insertar tal cual** en la página, después del
apartado «4 · El hallazgo». Si el proyecto quiere corregir algo, que lo corrija antes de publicar.

---

## 5 · Qué he hecho

Elegí una pregunta que se puede contestar con datos públicos y comprobables: cuánto importa
**cuándo** se gasta la luz, no solo cuánto. Descargué los precios horarios del PVPC del primer
trimestre de 2024 desde la API de Red Eléctrica, validé que hubiera exactamente 91 días × 24 horas
(**2.184 filas**, sin huecos) y calculé la media y la mediana para ver si la distribución estaba
torcida. Después agregué por mes y por hora del día, localicé la hora más barata y simulé una
factura de 270 kWh al mes comparando consumir a precio medio frente a consumir en la hora barata.
Los datos y las gráficas van dentro del propio HTML: la página funciona sin conexión y cualquiera
puede repetir el cálculo.

## 6 · Qué no he hecho

- **No he explicado la causa** del precio por horas: la producción solar y eólica no está en este
  conjunto de datos, así que el patrón se describe pero no se justifica con el mix de generación.
- **No he usado tu factura real**: es una simulación con 270 kWh al mes, no un análisis de un
  contrato concreto con sus peajes y cargos.
- **No he comparado con otros mercados** ni con otras tarifas (PVPC frente a precio fijo), que es
  donde estaría la decisión económica de verdad.
- **No he hecho previsiones**: todo es descriptivo sobre datos ya publicados.

## 7 · Qué he aprendido

Que el dato más importante no siempre es la media. La media (112,14 €/MWh) y la mediana
(109,57 €/MWh) están cerca, y eso ya dice algo: la distribución no tiene colas enormes. La
diferencia está en la hora: 4:00 sale a 82,22 €/MWh frente a una media de 112,14, y ese hueco es
lo que convierte un análisis en una decisión. También aprendí que **validar antes de analizar**
—91 días × 24 horas tienen que dar 2.184 filas— evita el error más caro, que es sacar una
conclusión de datos incompletos.

## 8 · Conceptos usados

- **PVPC**: precio voluntario para el pequeño consumidor, precio horario regulado.
- **Media frente a mediana**: una se desplaza con valores extremos; la otra no.
- **Agregación temporal**: agrupar por hora del día y por mes para encontrar patrones.
- **Huella del fichero**: `dc8c6786bf2a`, para saber que se trabajó sobre esos datos y no otros.
- **Reproducibilidad**: fuente citada, licencia respetada y datos dentro del propio HTML.
