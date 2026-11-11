# Fichas del lote de ideas — evidencia de la puerta (2026-11-05)

Sesión: convertir el lote de ideas de Instagram en proyectos. Aquí queda la prueba de que la puerta
`tools/verificar-fichas-proyecto.mjs` estaba **roja antes** de escribir las fichas y **verde al cerrar**,
con los recuentos reales de cada pasada. Nada de esto es una estimación: es la salida del comando.

## 1. Rojo de partida (puerta escrita, 1 ficha modelo)

Comando: `node tools/verificar-fichas-proyecto.mjs` — tras escribir la puerta y la ficha modelo P49.

```text
== Puerta de las fichas del lote de ideas (P49–P64) ==
Catálogo: F:/Proyectos/ProyectoServidor/aprender (54 proyectos)
P49  FALLA  100 comprobaciones
P50 … P64  FALLA  0 comprobaciones      (15 fichas sin escribir)
== Resumen ==
fichas presentes: 1/16
comprobaciones: 102
RESULTADO: ROJO — 28 comprobación(es) sin cumplir
EXIT=1
```

Los fallos eran los esperados de un rojo honesto: 15 fichas inexistentes, el índice y las rutas sin
escribir, `p56` y los ficheros de datasets aún sin crear, y tres fallos reales de la ficha modelo
(nombre de las APIs, cita literal del criterio y un falso positivo del marcador `TODO` frente a la
palabra castellana «todo»). Los tres se corrigieron en la ficha y en la puerta.

## 2. Estados intermedios (trabajo en paralelo)

- Con los 4 datasets nuevos publicados y las fichas P49–P58 y P60 escritas:
  `fichas presentes: 11/16 · comprobaciones: 1135 · ROJO — 10 fallos` (las 5 fichas P59/P61–P64).
- Con las rutas terminadas: `rutas OK 62 comprobaciones`; el rojo restante, solo las 5 fichas.

## 3. Verde de cierre

```text
== Puerta de las fichas del lote de ideas (P49–P64) ==
Catálogo: F:/Proyectos/ProyectoServidor/aprender (54 proyectos)
P49 OK 101 · P50 OK 98 · P51 OK 100 · P52 OK 98 · P53 OK 101 · P54 OK 91 · P55 OK 91
P56 OK 98 · P57 OK 96 · P58 OK 92 · P59 OK 90 · P60 OK 95 · P61 OK 93 · P62 OK 95
P63 OK 100 · P64 OK 97
== Índice y rutas ==
índice OK · rutas OK
== Resumen ==
fichas presentes: 16/16
comprobaciones: 1671
avisos: 2  (P59 y P61: su CSV aún no está copiado en datasets/csv/, no se comprueban filas × columnas)
RESULTADO: VERDE — todas las comprobaciones pasan
EXIT=0
```

Avisos, no fallos: `pixeles-digitos` y `transacciones-fraude` son dos de los 9 CSV que el portal añadió
después de la consolidación y que todavía no están copiados aquí. Sus fichas citan las filas × columnas
de la compilación del portal y no enlazan un CSV que no existe.

## 4. Las otras puertas de la sesión

| Puerta | Comando | Resultado |
| --- | --- | --- |
| Fichas del lote | `node tools/verificar-fichas-proyecto.mjs` | **VERDE · 1671 comprobaciones · 16/16 fichas** |
| Rutas ML | `node tools/verificar-rutas-ml.mjs` | **VERDE · 479 comprobaciones · 4/4 rutas · 48 conceptos** |
| Datasets nuevos | `datasets/_verificar-nuevos.ps1` | **VERDE · 147 criterios** |
| Datasets de la consolidación | `datasets/_verificar-fichas.ps1` | **VERDE · 85 criterios** (sin cambios) |
| Pruebas del proyecto | `npm test` | **8/8 en verde** |
| Enlaces del catálogo | `npm run check:links` | **82 comprobados: 79 vivos, 3 redirigen, 0 caídos** |

## 5. Correcciones hechas en la revisión del Lead (no estaban en la puerta)

La puerta comprueba literales del catálogo y formato; estas cuatro cosas las cazó la revisión a mano,
midiendo el CSV:

1. **`datasets/VERIFICACION-NUEVOS-2026-11-05.md`** decía que el volumen máximo de `precios-empresa`
   era 12 153 100 y que la ficha del portal (12 153 050) «se quedaba corta». Medido dos veces sobre el
   CSV: **12 153 050**, igual que la ficha del portal. Corregido el valor, la media (3 198 443) y el
   párrafo del supuesto desfase. También corregido en `datasets/FICHAS-NUEVOS-2026-11-05.md`.
2. **`marcha` de `frenadas-f1`**: el manifiesto declara 1-8 (lo dice el generador) y el fichero medido
   trae **3-8**. Se deja el manifiesto como lo genera el portal y se anota la diferencia en la ficha
   del dataset; la ficha de P62 usa el rango medido.
3. **P61 y el conjunto real de fraude**: la idea decía «UCI, CC BY 4.0». Comprobado en UCI el
   2026-11-05: el conjunto con CC BY 4.0 de tarjetas es *Default of Credit Card Clients* (30 000 × 23),
   que mide **morosidad, no fraude**; el de fraude es de Kaggle/ULB (~144 MB) y su licencia es la que
   declare su ficha. P61 lo dice así; corregidos el índice del lote y la decisión D-029, que afirmaban
   la identidad antigua.
4. **P64**: el xG total del CSV es **687,23**, no 687,3. Corregido.

## 6. Lo que no se toca

- El portal `F:\Proyectos\ProyectoServidor\aprender` se ha leído en solo lectura, incluido el catálogo
  (`sitio/proyectos.js`) y el generador de datasets: no se ha escrito nada allí.
- Sin commit ni push: los hace David.
- `datasets/datasets.json`, `datasets/FICHAS.md`, `datasets/VERIFICACION.md`,
  `datasets/_verificar-fichas.ps1` y `datasets/generar-datasets.mjs` quedan **intactos** (la puerta
  nueva fija además su hash para que no se toquen por accidente).
