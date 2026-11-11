# Código ejecutable de los proyectos (P66–P70) — evidencia

**Qué se ha hecho.** Cada uno de los cinco proyectos del lote de guardados tiene ahora su **código
completo y descargable**: carpeta `proyectos/<slug>/codigo/` con README, requisitos, datos de ejemplo,
fuentes comentadas paso a paso, `verificar.py` y ZIP al lado. La ficha enlaza el código y la lección del
temario de cada paso. Todo ejecutado de verdad; no hay una línea de esta entrega que no se haya corrido.

## Lo que hay en cada proyecto

| Proyecto | Código | Datos de ejemplo | Verificación propia | ZIP |
| --- | --- | --- | --- | --- |
| P66 homelab Docker | `docker-compose.yml`, `Caddyfile`, `app/app.py`, `sql/init.sql`, `verificar.py` | `tablon-inicial.csv` y la siembra SQL | 19 comprobaciones estáticas + **33 con Docker** | 12,6 KB · 13 ficheros |
| P67 lakehouse DuckDB | `lakehouse.py` + 4 SQL | los dos CSV del catálogo (CC0-1.0) | **14 comprobaciones** | 17,6 KB · 16 ficheros |
| P68 GitHub como fuente | `ingesta.py` (paginación, ETag, backoff, dedupe) | 3 páginas JSON + fixture | **19 comprobaciones** | 16,6 KB · 11 ficheros |
| P69 auditoría de seguridad | `auditar.py` (7 pasos, 7 categorías) | stack inseguro + capturas de cabeceras, TLS, permisos | **27 comprobaciones** | 17,8 KB · 17 ficheros |
| P70 modelos locales | `medir.py` (`--simulado` y `--ollama`), `comparar.py` | ficha real del modelo + latencias de ejemplo | **33 comprobaciones** | 17,6 KB · 16 ficheros |

Cada carpeta sigue el contrato de [`proyectos/COMO-DAR-CODIGO.md`](../proyectos/COMO-DAR-CODIGO.md):
comentarios `# Paso N · qué` / `# Por qué:` / `# Salida esperada:` / `# Si falla:`, al menos cinco
pasos, datos locales para ejecutar sin red, `requirements.txt` (aunque sea para decir que no hace falta
nada), `verificar.py` offline y `resultados/ejemplo-salida.txt` con la salida real.

## Ejecuciones reales (no simuladas)

- **P66 · Docker completo.** `python verificar.py --docker` → **33 comprobaciones, VERDE**:
  arranca los tres servicios (db, web, proxy), la web devuelve 3 filas, inserta otra (4), el puerto
  directo de la web está cerrado, el proxy responde por HTTPS con certificado local, `down`/`up`
  conserva la fila, la copia se toma con `pg_dump --clean`, se borra el volumen, arranca con 3 filas y
  **la restauración devuelve la cuarta**. La salida está en
  [`p66-homelab-docker/codigo/resultados/ejemplo-salida.txt`](../proyectos/p66-homelab-docker/codigo/resultados/ejemplo-salida.txt).
- **P67 · DuckDB.** `python verificar.py` → **14 comprobaciones, VERDE**: bronze 180/240 filas, silver
  180/240 con 0 filas malas, gold 3/6/3, junio de 29 días, sumas 14.295 unidades y 192.292,08 € y plan
  `TABLE_SCAN` + `HASH_GROUP_BY`.
- **P68 · GitHub.** `python verificar.py` → **19 comprobaciones, VERDE**, sin red: paginación con `Link`,
  un 429 con espera de 2 s, caché `ETag`/`If-None-Match` (segunda pasada 304,304,304), deduplicación y
  catálogo curado con licencias.
- **P69 · Auditoría.** `python verificar.py` → **27 comprobaciones, VERDE**: el auditor encuentra 5
  hallazgos altos y 6 medios en el stack inseguro de ejemplo, cubre las 7 categorías, redacta el secreto
  falso y es determinista.
- **P70 · Modelos locales.** `python verificar.py` → **33 comprobaciones, VERDE**: ficha real del modelo
  (`SmolLM2-135M-Instruct`, Apache-2.0, 134.515.008 parámetros, `gated:false`), 18 filas de medidas,
  resumen recalculado, determinismo byte a byte del modo simulado y comparación local/remoto.

## Puertas del repositorio

| Puerta | Comando | Resultado |
| --- | --- | --- |
| Código (estructura) | `node tools/verificar-codigo-proyectos.mjs` | **VERDE** · 5/5 proyectos · 193 comprobaciones |
| Código (con ejecución) | `node tools/verificar-codigo-proyectos.mjs --ejecutar` | **VERDE** · lanza los 5 `verificar.py` |
| Fichas | `node tools/verificar-fichas-proyecto.mjs` | **VERDE** · 35/35 fichas · 3.957 comprobaciones |
| Pruebas | `npm test` | **8/8** |

## Cómo se usa

```powershell
# Descargar y ejecutar uno: descomprime el ZIP o entra en la carpeta
cd proyectos/p67-lakehouse-duckdb/codigo
python -m pip install -r requirements.txt
python lakehouse.py todas        # o el comando del README
python verificar.py              # VERDE si todo cuadra

# Empaquetar de nuevo tras un cambio
powershell tools/empaquetar-codigo.ps1 -Proyecto p67-lakehouse-duckdb
```

Los ZIP excluyen `.env`, `copias/`, `__pycache__` y artefactos generados (`.db`, `.duckdb`, `.pyc`): son
para ejecutar el proyecto, no para repartir secretos ni basura.

## Segunda tanda: P42, P36, P41 y P37 (misma fecha, noche)

Cuatro proyectos más con código completo, siguiendo el mismo contrato y comprobados ejecutando:

| Proyecto | Código | Datos de ejemplo | Verificación real | ZIP |
| --- | --- | --- | --- | --- |
| P42 ingesta incremental | `ingerir.py`, `staging.py`, `cuarentena.py` | snapshot 400×12 (CC0-1.0) + 3 capturas reales de OpenF1 | **26 comprobaciones**: bruto con sha256, 4 lotes, reejecución 0 nuevas, huecos rellenados, 429 con esperas [1,2], esquema roto a cuarentena, sin red | 26 KB · 11 ficheros |
| P36 pandas sin perder filas | `limpiar.py` | `ventas-mensuales` + fixture sucio de 9 filas | **23 comprobaciones**: 180 filas y 0 nulos, tipos, grano 3×60, totales 14.295 / 192.292,08 €, junio de 29 días, 9 → 3 válidas/6 rechazadas, sha256 intacto | 13,8 KB · 7 ficheros |
| P41 limpieza con contrato | `contrato.py`, `limpiar.py` | muestra de 300 filas del CSV del portal + fixture de 12 con 4 defectos | **35 comprobaciones**: 9 reglas, cuarentena, 8+4=12, valores originales, idempotencia, contrato declarado | 22,4 KB · 14 entradas |
| P37 scikit-learn sin autoengaño | `pipeline.py` | `clientes-churn` (200×5) | **51 comprobaciones**: 5 pliegues, holdout 140/60 con exactitud 0,600 > 0,533 y AUC 0,739, matriz que suma 60, prueba de que el escalador no vio el test, reproducibilidad byte a byte | 14,9 KB · 11 entradas |

Las cuatro fichas de `proyectos/fichas-portfolio/` llevan ya la sección **«Código y lecciones por paso»**
(7–8 lecciones del temario cada una) y los enlaces al README y al ZIP.

**Puerta de código con la segunda tanda:** `node tools/verificar-codigo-proyectos.mjs --ejecutar` →
**9/9 proyectos, 350 comprobaciones, VERDE**. Fichas de todos los lotes: **35/35, 4.002
comprobaciones**. `npm test` 8/8.

## Tercera tanda: 13 proyectos más (2026-11-07)

Con estas tres tandas, **22 de los 35 proyectos con ficha tienen código ejecutable** (el 63 %). Todos
verificados ejecutando su `verificar.py` y con su sección «Código y lecciones por paso» en la ficha.

| Proyecto | Comprobaciones de su verificador | ZIP |
| --- | ---: | --- |
| P49 empresa y sector | 27 | 84,2 KB |
| P50 modelo de 3 estados | 26 | 14,7 KB |
| P51 DCF y comparables | 29 | 15,9 KB |
| P52 riesgo de crédito | 26 | 17,2 KB |
| P53 dashboard de cartera | 27 | 14,3 KB |
| P54 simulador de dados | 13 | 16,7 KB |
| P55 simulador de Kelly | 17 | 16,4 KB |
| P57 Black-Scholes y Monte Carlo | 19 | 19,3 KB |
| P58 ecuación de onda | 14 | 45,1 KB |
| P61 métricas desbalanceadas | 21 | 46,5 KB |
| P62 frenada de dos pilotos | 19 | 19,2 KB |
| P63 ventana de undercut | 19 | 14,8 KB |
| P64 fútbol y Monte Carlo | 23 | 19,4 KB |

Destacan P57 (Black-Scholes 3,796263 € frente a Monte Carlo 3,792085 €, diferencia 0,67 errores estándar,
y convergencia ×32,37 de 10³ a 10⁶ caminos), P58 (CFL 0,6364 ≤ 0,7071, caso inestable a 1e27, orden de
error 2,00–2,22) y P55 (Kelly 10 %; 5 % crece +0,003788 y no arruina; 20 % arruina el 85 %; 60 % el
100 % y pierde −0,153338 por apuesta).

**Puerta de código:** `node tools/verificar-codigo-proyectos.mjs --ejecutar` → **22/22, 837
comprobaciones, VERDE**. Fichas de los tres lotes: **35/35, 4.128 comprobaciones**. Durante la
integración se corrigieron dos verificadores (P58 y P62) que fallaban solo por imprimir Unicode en una
consola cp1252: ahora fuerzan UTF-8 en stdout; el fallo era de la puerta, no del proyecto.

## Cuarta tanda: 13 proyectos más (2026-11-07, madrugada) — el catálogo completo

Con esta tanda **los 35 proyectos con ficha tienen código ejecutable y verificado** (35/35). Los 13
últimos:

| Proyecto | Comprobaciones | ZIP |
| --- | ---: | --- |
| P35 NumPy de verdad | 23 | 13,4 KB |
| P38 XGBoost desequilibrado | 26 | 47,2 KB |
| P39 embudo y cohortes | 26 | 22,2 KB |
| P40 A/B test completo | 24 | 22,7 KB |
| P43 NLP clásico a embeddings | 19 | 23,0 KB |
| P44 LLM por dentro | 22 | 25,3 KB |
| P45 RAG sobre el temario | 22 | 30,2 KB |
| P46 agentes con herramientas | 22 | 26,4 KB |
| P47 DAG con reintentos | 25 | 25,8 KB |
| P48 imágenes 8×8 | 26 | 100,5 KB |
| P56 backtest de media móvil | 19 | 80,0 KB |
| P59 red neuronal desde cero | 29 | 100,8 KB |
| P60 regresión por kernel | 25 | 14,0 KB |

Resultados que enseñan: **P44** BPE de 300 símbolos y 265 fusiones reentrenadas solo con el train,
reconstrucción 182/182 y perplejidad 124,184 → 5,915 al ampliar el contexto; **P45** RAG con índice
tf-idf de 897 términos, 9/9 preguntas contestables y 3/3 «no está en el corpus»; **P46** agente con 3
herramientas, esquema que rechaza 5 salidas malas e inyección detectada sin obedecer; **P48** SVM 0,914
frente al 0,10 del azar y 0,525 al particionar por vecindad (sesgo de casi duplicados declarado);
**P47** DAG con reintentos 0,1/0,2 s e idempotencia de 12 claves; **P56/P59/P60** backtest, red desde
cero (error relativo del gradiente 4,7e-09) y kernel (con la extrapolación de P60 documentada).

**Puerta de código:** `node tools/verificar-codigo-proyectos.mjs --ejecutar` → **35/35 proyectos,
1.346 comprobaciones, VERDE**. Fichas: **35/35, 4.264 comprobaciones**. Durante la integración se
corrigió P47 (imprimía Unicode en consola cp1252; ahora fuerza UTF-8), igual que antes P58 y P62.

## Lo que falta

El resto de proyectos del catálogo (P35–P64) aún no tienen código. El orden acordado en el contrato es:
datos e ingesta (P42, P31, P41, P11) → limpieza y análisis (P36, P37, P39, P40, P49, P53) → LLM y
agentes (P43–P46, P59) → ML y cuant (P38, P56, P61, P35, P48) → simulación y matemáticas (P54, P55,
P57, P58, P60). Cada alta sigue el mismo contrato y pasa las mismas puertas; está en el backlog.

Sin commit ni setup: los hace David.
