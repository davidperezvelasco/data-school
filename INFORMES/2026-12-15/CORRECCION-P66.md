# Corrección P66 · «La factura de la luz»

Rama `codex/regresion-navegadores` · commit `a8b2925`.

## Qué estaba mal

En `recursos/paquetes-fuente/P66-codigo/factura.py` (función `coste`) el traslado se calculaba con
`a_mover = CONSUMO_DIA_KWH * DESPLAZAR` = **2 kWh**, y se retiraban 0,5 kWh de cada una de las 4
horas caras. Con consumo plano de 10 kWh/día, cada hora consume 10/24 = **0,4167 kWh**, así que
retirar 0,5 kWh dejaba consumo negativo (−0,0833 kWh) y un ahorro publicado físicamente imposible:
«0,4372 → 0,3328 €/día, 3,13 €/mes, 23,88 %».

La definición correcta es «traslada el 20 % de la energía consumida en las cuatro horas más caras a
las cuatro más baratas», es decir `a_mover = kwh_hora * HORAS_CARAS * DESPLAZAR` = **0,3333 kWh**, se
retira `a_mover/4` de cada hora cara y se añade `a_mover/4` a cada hora barata.

## Qué cambié, archivo a archivo

- **`recursos/paquetes-fuente/P66-codigo/factura.py`** — `a_mover = kwh_hora * HORAS_CARAS * DESPLAZAR`.
  Reescrito el paso 3 sobre un diccionario de consumos horarios (`consumos`) con la nueva función
  `_validar_consumos` que lanza `ValueError` si no hay 24 horas, si algún consumo es negativo o si la
  suma no es 10 kWh; se valida **antes y después** del traslado. Docstring y comentarios del paso 3
  actualizados. `coste` devuelve además `consumos` para que el verificador inspeccione las invariantes.
- **`recursos/paquetes-fuente/P66-codigo/verificar.py`** — valores nuevos (trasladado 0,4198, ahorro
  diario 0,0174, mensual 0,52, porcentual 3,98) y tres comprobaciones nuevas de las dos invariantes
  (24 consumos, ninguno negativo, suma 10 kWh tras el traslado). De 17 a **20 comprobaciones**.
- **`recursos/paquetes-fuente/P66-codigo/README.md`** — resumen (0,4198 €/día, 0,52 €/mes, 3,98 %),
  bloque «Salida esperada» y recuento del verificador (20 comprobaciones).
- **`recursos/paquetes-fuente/P66-codigo/resultados/ejemplo-salida.txt`** — regenerado con
  `python -I factura.py`.
- **`recursos/paquetes/P66-codigo.zip`** — regenerado con `node _paquete-nuevos-paquetes.mjs --solo P66`
  (6 ficheros, nuevo sha256 `139a7984…`).
- **`sitio/salidas-paquetes.js`** — bloque P66 actualizado con la salida real nueva (el generador
  `_generar-salidas-paquetes.py` no existe en el repo; se editaron las dos líneas citando las cifras).
- **`docs/PAQUETES-Y-APRENDIZAJE.md`** (línea 206) — 0,4372 → 0,4198 €/día, 0,52 €/mes y 20 comprobaciones.

No se tocaron `web/` (generado), `_htm-tmp.mjs`, `capturas/proyectos/proyecto-finanzas-390-nueva.png`
ni `docs/revision-ui/estados-2026-11-13.json` (restaurado con `git checkout` tras `test:estados`).

## Salida literal nueva (`python -I factura.py`)

```text
datos: 1440 horas · 60 días · 24 horas del día
precio medio: 43.72 €/MWh
horas caras: 19, 20, 21, 22 · horas baratas: 12, 13, 14, 15
coste diario base (10 kWh): 0.4372 € · trasladando el 20 %: 0.4198 €
ahorro: 0.0174 €/día · 0.52 €/mes · 3.98 %
lectura: el ahorro sale de mover consumo, no de consumir menos; si no se puede mover, no existe.
límite: 60 días sintéticos y un consumo plano; no hay tarifas fijas, impuestos ni potencia contratada.
```

Valores exactos (sin redondear): base 0.437242777… · trasladado 0.419839416… · ahorro_dia
0.017403361… · ahorro_mes 0.522100833… · ahorro_pct 3.980251… · suma de consumos 10.0, mínimo
0.33333, 24 horas.

## Recuentos de las puertas (tras `npm run build`)

| Puerta | Resultado | Esperado |
| --- | --- | --- |
| `npm test` | **142 comprobaciones, 0 fallos** | 142/0 |
| `npm run test:tipografia` | **69/69** | 69/69 |
| `npm run test:usabilidad` | **133/133** | 133/133 |
| `npm run test:interfaz` | **21/21** | 21/21 |
| `npm run test:estados` | **37/37** | 37/37 |
| `npm run test:offline` | **100** | 100 |

Verificador del paquete: `python verificar.py` → 20 comprobaciones, VERDE.
