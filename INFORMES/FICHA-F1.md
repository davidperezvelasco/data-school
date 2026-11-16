# Proyecto de datos · Fórmula 1 — ficha

Los ocho apartados, con las cifras del análisis del 2026-11-16. El fichero listo para publicar es
**`INFORMES/f1.html`**. Los apartados 1 y 2 son los que ya estaban escritos; se completan con los
números reales.

---

## 1 · La pregunta

**¿Cuánto se gana de verdad adelantando en la salida?**

Todo el mundo sabe que salir delante ayuda, pero no cuánto. La pregunta concreta: en la Fórmula 1,
**un piloto que gana posiciones desde la parrilla, ¿termina mejor de lo que salió?** Y al revés:
¿cuántas veces se pierde la carrera en la salida?

Se contesta con datos públicos de todas las carreras, comparando la posición de salida con la de
llegada, y separando por circuito (Mónaco no es Monza) y por tramo (1950-1999 / 2000+).

## 2 · Los datos y su fuente

- **Fuente:** resultados históricos de la API pública **jolpica** (`https://api.jolpi.ca/ergast/f1/`),
  la continuación mantenida de Ergast.
- **Cliente:** no hay paquete instalable `jolpica-f1` (comprobado: no está en PyPI ni en npm), así que
  el cliente es `proyectos/f1-adelantamientos/descargar.py`, que pagina la API y guarda el crudo.
- **Qué se usa:** por carrera, la parrilla (`grid`), la posición final (`positionOrder`) y el estado,
  más el circuito y el año.
- **Tamaño real:** **26.313 filas piloto-carrera**, **1.169 carreras**, **77 temporadas** (1950–2026),
  820 pilotos y 78 circuitos. Crudo guardado con su huella (77 ficheros, 20 MB).
- **Periodo:** de 1950 a la última temporada publicada, separado en **1950–1999** y **2000+**.
- **Licencia:** datos abiertos; se cita la fuente.

## 3 · El proceso

1. Descargar las 77 temporadas paginando de 100 en 100, con esperas cuando la API responde 429.
2. Guardar el JSON en crudo y su sha256; normalizar a un CSV con una fila por piloto y carrera.
3. Validar y conciliar: 26.313 filas − 89 con dos coches del mismo piloto (años 50) = 26.224;
   − 266 salidas desde el pit lane (parrilla 0) = **25.958 salidas comparables**.
4. Calcular **dos medidas**: parrilla completa (con el abandono en su posición) y solo los que llegan
   (reordenados entre sí).
5. Agrupar por circuito y por tramo.

## 4 · El hallazgo

| Dato | Valor |
|---|---|
| Salidas comparables | 25.958 |
| Acaban más arriba | **51,0 %** |
| Acaban más abajo | 39,4 % |
| Movimiento medio (parrilla completa) | **5,33 puestos** |
| Movimiento medio (solo los que llegan) | **2,01 puestos** |
| Movimiento que aportan los coches que no acaban | **51,2 %** |

**La mitad del movimiento lo producen coches que no acaban (51,2 %).** En bruto, la F1 antigua se movía mucho
más (6,31 puestos frente a 3,98), pero abandonaba la mitad de la parrilla (50,7 % frente a 22,4 %).
Entre los que llegan, la F1 moderna se mueve **más** (2,18 frente a 1,81).

**Por circuito:** los que más mueven la parrilla son Indianápolis (8,15; incluye las 500 Millas de
1950–1960), Phoenix (8,03) y Nivelles (7,75). Los que menos, Madring (2,18), Algarve (2,55) y
Boavista (2,87): los circuitos modernos mueven entre 2 y 3 puestos.

## 5 · Qué he hecho

Elegí una pregunta que se puede contestar con datos públicos y comprobables. Descargué todas las
carreras con un cliente propio (la API no tiene paquete instalable), guardé el crudo con su huella y
validé el tamaño antes de analizar: 26.313 filas, 1.169 carreras, 77 temporadas. Al mirar los datos
descubrí que había que separar dos cosas que se suelen mezclar: lo que se gana adelantando y lo que se
gana porque el de delante se retira. Por eso publico dos medidas y no una: con todos los que salen
(5,33 puestos de movimiento medio) y solo con los que llegan (2,01). Comparé por circuito y por tramo,
y comprobé que la sensación de que antes se adelantaba más es, en buena parte, el efecto de que antes
abandonaba la mitad de la parrilla. El código y los datos están en el repo y se pueden repetir.

## 6 · Qué no he hecho

- **No mido la primera vuelta**: la fuente no trae la posición al paso por la vuelta 1; mido de la
  parrilla a la meta. (La pregunta inicial hablaba de «la salida»; lo que se mide es el cambio de
  posición hasta la meta.)
- **No separo adelantamiento de error**: un piloto que se sale y pierde cinco puestos aparece igual que
  uno que se deja pasar.
- **No corrijo por coche**: no digo si el que sube lo hace por pilotaje o por tener un coche superior.
- **No uso telemetría, tiempos de vuelta ni neumáticos**: no hacen falta y multiplican el tamaño.
- **Incluyo las 500 Millas de Indianápolis** en el cómputo global; se avisa y se da la alternativa.

## 7 · Qué he aprendido

Que **la primera cifra que sale suele estar sesgada**. Si se cuenta solo a los que llegan, la media
sale +3,2 puestos a favor de todo el mundo, lo cual es imposible: era el efecto de quitar a los que
abandonan. Al separar las dos medidas, el resultado cambia de signo: la F1 antigua se movía más en
bruto, pero menos entre los que terminaban. También que **una fuente vieja tiene rarezas** (pilotos con
dos coches en una carrera) que hay que contar y apartar, no borrar.

## 8 · Conceptos usados

- **Parrilla y orden de meta**: `grid` y `positionOrder`, la base del cálculo.
- **Doble medida**: parrilla completa frente a solo los que llegan; sin separarlas, el resultado se
  atribuye a lo que no es.
- **Efecto de composición**: el abandono cambia la media sin que nadie haya adelantado.
- **Tramo histórico**: 1950–1999 frente a 2000+, para comparar épocas.
- **Huella del fichero**: `ade23bf3b79a` (CSV) y una por cada JSON crudo, en `huellas.json`.
- **Reproducibilidad**: cliente, validación y análisis en el repo, con pruebas.
