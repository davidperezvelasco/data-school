# F1 · los datos (descarga, crudo y validación)

Hecho el **2026-11-16**. Cliente y validación: `proyectos/f1-adelantamientos/descargar.py`.

## 1 · Fuente y cliente

- **Fuente:** API pública **jolpica** (`https://api.jolpi.ca/ergast/f1/`), la continuación mantenida de
  Ergast. Devuelve resultados de todas las carreras desde 1950.
- **Cliente:** no existe paquete instalable `jolpica-f1` en PyPI ni en npm (comprobado hoy:
  `pip install jolpica-f1` → *no matching distribution*). Se escribió un cliente mínimo
  (`descargar.py`) que habla el mismo protocolo contra la API, pagina de 100 en 100 y respeta los
  `429` de la API con esperas crecientes. Queda en el repo y se puede repetir.
- **Qué se guarda:** por temporada, el JSON **en crudo** tal cual llega
  (`data/raw/resultados-<temporada>.json`, 77 ficheros, 20 MB) y su **sha256**
  (`data/raw/huellas.json`). Además, un CSV normalizado con una fila por piloto y carrera.

## 2 · Cuántas filas hay (lo que pedía el paso)

| Comprobación | Valor |
|---|---:|
| Temporadas | **77** (1950 → 2026) |
| Carreras | **1.169** |
| Filas piloto-carrera | **26.313** |
| Pilotos distintos | **820** |
| Circuitos distintos | **78** |
| Filas con dos coches del mismo piloto (años 50) | **89** (se apartan del cálculo) |
| Sin puesto de salida / sin puesto de meta | **0 / 0** |
| Fuera de rango en parrilla o meta | **0 / 0** |
| Duplicados inesperados | **0** |

Huella del CSV: `ade23bf3b79afcc58b8210502301eb597ad9508bc75e14130b3033913d52e594`.

## 3 · Qué se comprueba antes de analizar

1. Que cada temporada tenga al menos una carrera (ninguna vacía).
2. Que todos los pilotos tengan puesto de salida (0 = boxes, se excluye del cálculo) y puesto de meta.
3. Que no haya dos filas idénticas de (temporada, ronda, piloto). Las 89 que hay son **reales**: en los
   años 50 un piloto podía correr dos coches en el mismo Gran Premio (relevos, coches compartidos).
   Se cuentan y se apartan en el análisis; no se borran del crudo.
4. Que el reparto de goles/posiciones no tenga valores imposibles (parrilla y meta entre 0 y 40).

## 4 · Lo que no se guarda (y por qué)

- **Tiempos de vuelta, telemetría, neumáticos:** no hacen falta para la pregunta y multiplican el
  tamaño. La ficha lo dice en «qué no he hecho».
- **Sesiones de entrenamientos y clasificación:** solo interesa la parrilla y el resultado.

## 5 · Reproducirlo

```sh
cd proyectos/f1-adelantamientos
python descargar.py        # reanuda: no vuelve a pedir las temporadas ya guardadas
python analisis.py
python -m pytest pruebas -q
```
