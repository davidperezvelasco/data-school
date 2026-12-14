# REVISION-cruzada-contenido.md — Data School (entrega de contenido 15/12/2026)

**Revisor:** subagente de revisión (familia de modelos distinta a la de los autores).
**Fecha:** 2026-12-14 · **Alcance:** `git diff 7903b47 8c4d355` (194 ficheros: fichas `conceptos/f00..f12`, evidencia `conceptos/verificacion/*.py|*.sql` y `salidas/*.txt`, `tools/verificar-conceptos.ps1`) y su espejo en el producto (`F:\Proyectos\ProyectoServidor\aprender\contenido` y `\.verificacion`).
Solo lectura: no se ha editado, ni `git add/commit/push` en ningún fichero de contenido.

## Veredicto

**Publicable con correcciones** — 1 hallazgo que exige corrección (figura de `datos-de-mercado` desincronizada respecto a su propio pie de figura) y 1 imprecisión técnica menor; todo lo demás (fórmulas, HMAC, paridad, evidencia, métricas) verificado y correcto.

---

## Tabla de hallazgos (por gravedad)

| id | fichero:línea | qué está mal | cómo lo comprobé | corrección propuesta |
|---|---|---|---|---|
| H1 | `conceptos/f04/datos-de-mercado-y-acciones-corporativas.md:126-129` (pie de figura) frente a `conceptos/figuras/datos-de-mercado-acciones-bruto-ajustado-acumulada.svg` y `conceptos/figuras-fuente/datos-de-mercado-y-acciones-corporativas-1.py` (ambos también en el producto, hash idéntico) | El pie de figura se corrigió con la serie nueva («el 16 de febrero sube un 45,63 %», «termina en 156», «+56 %»), pero la **figura sigue mostrando la versión vieja**: su generador usa una serie de 18 semanas distinta y una metodología de «salto real = (bruto+div)/bruto_previo» que produce etiquetas «split: +0,00 % ese día», «dividendo: −1,99 % ese día», «contrasplit: +0,00 % ese día» y un índice ajustado que acaba en **97,9**, no en 156. Contradicción visible para el lector. | Ejecuté la lógica del generador (`figuras-fuente/...-1.py`): `python -I -c "..."` reproduciendo `factor`/`salto_real` → `indice final normalizado: 97.8977`, «evento en fecha ex 6 salto +0.00 %, ex 11 −1.99 %, ex 17 +0.00 %». El SVG sin texto legible que lo confirme (`split: +0.00% ese día`, `dividendo: -1.99% ese día`). `git log -- conceptos/figuras/...` → último toque `ffc113a`, no en esta entrega. | Regenerar la figura con la misma serie de 7 puntos y la metodología de divisor que ya usa el bloque 1 del propio fichero (que sí produce 150/138/148/156 y +45,63 %), o revertir el pie para que describa la figura actual. Reconocido como «pendiente» por WP-14 §9.1, pero sigue publicado. |
| H2 | `conceptos/f04/protocolos-iot.md:98` («LoRaWAN ronda 51 bytes en EU868») y `:327` («payload LoRaWAN tope ~51 bytes») | «51 bytes» se presenta como el tope/máximo del payload EU868, cuando 51 es el **mínimo** (DR0/SF12); el máximo real es **222 bytes** en DR5/SF7. | Conocimiento de la especificación LoRaWAN 1.0.4 (tabla de payload por data rate); no contradice la evidencia ejecutada (el bloque solo compara `4 <= 51`). | Matizar: «51 bytes es el caso peor (DR0/SF12); el tope sube a 222 en DR5/SF7». No rompe la lección. |

---

## Resultados por comprobación

### 1. Fórmulas y números corregidos

**(a) `f06/calibracion.md`** — verificado aritmética y coherencia interna:

- Desigualdad: `p·200 > (1−p)·2000 ⇒ 2200p > 2000 ⇒ p > 2000/2200 = 0,90909…`. El texto dice `p > 0,909`. **Correcto.**
- Ejemplo: modelo dice 0,92, realidad 0,6. `VE(0,92) = 0,92·200 − 0,08·2000 = 184 − 160 = +24 €` (concede); `VE(0,6) = 120 − 800 = −680 €` (realidad: deniega). El texto «te hace firmar créditos que no deberías» es **coherente**. (`python -I -c "print(0.92*200-0.08*2000, 0.6*200-0.4*2000, 2000/2200)"` → `24.0 -680.0 0.9090909090909091`).
- ECE del ejemplo: `(6 + 7,5 + 6 + 13,5 + 14)/1000 = 47/1000 = 0,047`. **Correcto.**
- Brier diminuto: `(0,01 + 0,09 + 0,09 + 0,04 + 0,16)/5 = 0,39/5 = 0,078`. **Correcto.**
- Las cifras `AUC 0.816`, `Brier 0.1750 → 0.2101`, `Brier sin calibrar 0.2437 / calibrado 0.1599`, `extremos 100%` coinciden con `conceptos/verificacion/salidas/calibracion--02.txt` y `--03.txt` (reejecutados, ver §3). Práctica (ECE 0,096) y quizzes coherentes.

**(b) `f04/enmascarado-y-retencion.md` (HMAC-SHA256)** — recalculado con la clave y mensajes del ejemplo:

`python -I -c "import hashlib,hmac; c=b'clave-secreta-de-ejemplo'; print(*[hmac.new(c,t.encode(),hashlib.sha256).hexdigest()[:12] for t in ('12345678A','12345678A','87654321B')])"`
→ `ecc0d61f9031 ecc0d61f9031 680352772cac`. Coincide con lo escrito en **las cuatro copias**: ficha `.md` (L87), evidencia `.py` (`enmascarado-y-retencion--01.py`) y ambos espejos del producto (`.md` de `contenido/f04/` y `.py` de `.verificacion/`). La salida guardada coincide también.

### 2. Paridad archivo ↔ producto y `tools/cifras.py`

- SHA-256 de cada ficha `conceptos/fNN/*.md` (archivo) frente a `contenido/fNN/*.md` (producto): **464 = 464, 0 diferencias**. Comando: `Get-FileHash -Algorithm SHA256` por fichero, comparando por ruta relativa `fNN/nombre.md`. (Los 4 `.md` extra del archivo son `INDICE*.md`, `README.md` y `figuras/LEEME.md`, no fichas.)
- `python -I tools/cifras.py` → **464** conceptos en archivo, **464** en producto, **462** con evidencia en ambos; sin evidencia: `fuentes-y-canales`, `rutas-de-aprendizaje` (ambas presentes en el producto). Coincide con lo esperado.

### 3. Muestra de evidencia ejecutada

Semilla fija **`20261214`**. Muestreo aleatorio de 40 scripts (`.py` + `.sql`) de `conceptos/verificacion/`, ejecutados con `python -I` (SQL vía DuckDB 1.5.6, lógica de `_ejecutar-sql.py`), 120 s máx, sin red, salida comparada byte a byte con `salidas/<id>.txt`:

- **40/40 IGUAL** (incluye 1 SQL: `sql-joins--01.sql`).
- Además reejecuté **19** fichas nuevas/modificadas de esta entrega (calibracion ×3, enmascarado ×1, certificaciones, terminal-y-shell, iam-y-permisos-cloud, protocolos-iot ×2, rate-limit ×2, metricas-de-clustering--02, datos-de-mercado--01, y los 6 bloques de las 3 fichas nuevas f08): **19/19 IGUAL**.
- **Total: 59/59 coinciden, 0 diferencias.**

Nota metodológica reproducible: `python -I` ignora `PYTHONIOENCODING` y hace que `print('·')` emita el byte cp1252 `0xb7`, por lo que un script con `·` en la salida **no** se reproduce contra la evidencia UTF-8 con `-I` a secas. La reproducción fiel es `python -I -X utf8` (verificado: `-I` → `b'\xb7'`, `-I -X utf8` → `b'\xc2\xb7'`). Los 40 del muestreo eran ASCII y no lo necesitaron; los 19 no-ASCII se ejecutaron con `-I -X utf8`. La evidencia guardada es UTF-8 limpia (verificado byte a byte en `benchmark-de-modelos-locales--01.txt`, contiene `0xC2 0xB7`, no `0xEF 0xBF 0xBD`).

### 4. Las 5 fichas nuevas del producto

Leídas enteras y verificadas sus cifras contra la evidencia ejecutada (todas IGUAL, §3):

- `f03/rate-limit-y-cache-de-api`: token bucket (6 sin espera, 6 en cola, 2,90 s total, 0,24 s media, último inicio 3,5 s) y caché (3 sin red, 2 revalidaciones, 5 descargas, 50 %) coinciden con `salidas/rate-limit-y-cache-de-api--01/--02.txt`. Fórmulas (token bucket, backoff con jitter, ETag/TTL) correctas. Quiz del leaky bucket («5 al instante, la última espera 1,5 s») correcto.
- `f04/protocolos-iot`: CONNECT 23 bytes / remaining length 21; tabla QoS 60.000/66.000/74.000 (+14.000 = +23 %); CoAP 18 bytes; `mqtt = 1+1+2+16+4 = 24` bytes. Coinciden con `salidas/protocolos-iot--01/--02.txt`. Fórmulas de varint, bytes(q) y CoAP correctas. **Única imprecisión: H2 (51 bytes).**
- `f08/benchmark-de-modelos-locales`: TTFT media/p50/p95/max 0,584/0,485/1,364/1,620; TPS media/p50/min 66,2/67,0/57,7; pesos 14/7/3,5 GB; bootstrap p95 [0,571;1,620] (1050 ms) y media [0,471;0,735] (264 ms). Coinciden con `salidas/benchmark-de-modelos-locales--01/--02.txt`.
- `f08/deteccion-de-texto-ia`: corpus 29 textos (15 humanos/14 IA); matriz umbral 0,57 = VP12/FP3/FN2/VN12; precisión 0,80, recall 0,86, F1 0,83; tabla de PPV por prevalencia (1 %→0,14 … 100 %→1,00). Coinciden con `salidas/deteccion-de-texto-ia--01/--02.txt`. La cuenta «al 5 % se marcan 88 y 48 son humanos» cuadra (0,8·0,05·1000=40 VP vs 0,05·0,95·1000≈47,5 FP).
- `f08/evaluacion-de-rag`: macro P@3 0,417, R@3 0,542, MRR 0,625, hit@3 0,75; fidelidad A 0,80 (8/10), B 0,73 (8/11). Coinciden con `salidas/evaluacion-de-rag--01/--02.txt`.

Enlaces: las 5 usan citas textuales de fuentes reales (RFC 9110/9111/6585/7252, OASIS MQTT 5.0, LoRa Alliance 1.0.4, Pope 2023, Kwon 2023, Solaiman 2019, Liang 2023, Sadasivan 2023, Es et al. 2023, Manning 2008, Gao 2023) y wikilinks internos. Verifiqué que los 23 wikilinks usados resuelven a ids de concepto existentes (0 rotos). No hay URLs inventadas.

### 5. Barrido de erratas y cifras

- Verifiqué los diffs de corrección numérica de f01/f02 (`valor-esperado` 12,25 vs 15,1667; `varianza-y-desviacion` 5,8333/2,9167 y «17 %»; `tamano-muestral` DEFF 1,95→3,45, 1/0,85=1,176, «34 %» de potencia con la fórmula `n ∝ (z_{1−α/2}+z_{1−β})²`): **todas cuadran**.
- Reejecuté `metricas-de-clustering--02.py`: la regla elige **k = 3** con 6 referencias (prosa coherente: «con 6 el resultado ya orienta»). **Correcto.**
- Reejecuté `datos-de-mercado--01.py`: la serie ajustada produce `[100, 103, 150, 138, 148, 156, 156]`, saltos `+45,63 %` (split), `+7,25 %`/`+9,42 %` (dividendo) y finales `56,0`/`17,0`, **coincidiendo con la tabla y el pie del fichero**. La volatilidad 0,2545/0,1878 y «36 % más nervioso» (0,2545/0,1878 = 1,355) cuadran. **El único desajuste es la figura (H1).**
- No encontré bloques `python verificable` cuyo `# ->` publicado contradiga la evidencia guardada en los ficheros muestreados/objetivo (59 scripts, §3).

### 6. Honestidad de las métricas

- `fuentes-y-canales` y `rutas-de-aprendizaje`: **0** ficheros de evidencia y **0** bloques `verificable` (comprobado con `glob` de `conceptos/verificacion/<id>--*.*` y `Select-String 'verificable'`).
- `tools/cifras.py` reporta **462** con evidencia y lista explícitamente estas dos como «Sin evidencia ejecutada». **Ninguna cifra las cuenta como verificadas.** (Las otras 3 que la revisión previa `REVISION-deepseek.md` marcaba sin código —`terminal-y-shell`, `iam-y-permisos-cloud`, `certificaciones-de-datos`— ahora sí tienen evidencia, añadida en esta entrega; verificado en §3.)

---

## Lo que NO pude comprobar y por qué

1. **La suite completa del producto** (`verificar-ejemplos.ps1` íntegro): no la lancé para no escribir en el árbol del producto mientras otro agente puede estar trabajando; en su lugar reejecuté su misma lógica de comparación (salida `python`/DuckDB vs `salidas/*.txt`) sobre 59 scripts, todos iguales.
2. **Figuras de `f00`–`f12` en general**: solo auditó la de `datos-de-mercado` (H1), que es la que WP-14 había marcado como pendiente; no re-rendericé las 370 SVG.
3. **Enlaces externos vivos** de las 5 fichas nuevas: no se hace `npm run check:links` sobre ellas (citan fuentes bibliográficas textuales, sin URLs); la validación de enlaces en vivo queda fuera de esta muestra.
4. **`git status` del producto**: el árbol del producto (`F:\Proyectos\ProyectoServidor\aprender`) no es este repositorio; la paridad se estableció por hash de fichero (464/464), que es la prueba pedida.
