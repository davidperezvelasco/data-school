# Cómo se da código ejecutable a un proyecto

**Qué es este documento.** El contrato de la entrega de código de un proyecto con ficha: el proyecto
**entero** en una carpeta que se puede descargar, instalar y ejecutar en el ordenador de David, comentado
paso a paso, con datos de ejemplo para que funcione sin descargar nada y con la lección de cada paso
enlazada al temario. La ficha P66 (`proyectos/fichas-guardados/p66-homelab-docker.md`) y su código
(`proyectos/p66-homelab-docker/codigo/`) son el modelo.

## La regla

> Un proyecto no está terminado cuando la ficha se lee: está terminado cuando alguien se descarga la
> carpeta, ejecuta los comandos del README y su `verificar.py` devuelve 0.

## Estructura (obligatoria)

```text
proyectos/<slug>/
├── <slug>-codigo.zip          # el mismo contenido que codigo/, listo para descargar
└── codigo/
    ├── README.md              # qué es, requisitos, instalación, ejecución, verificación, mapa paso→lección
    ├── requirements.txt       # dependencias; si no hay, el fichero existe con un comentario que lo diga
    ├── datos-ejemplo/         # al menos un dato local: el proyecto funciona sin red ni descargas
    ├── src/ o ficheros .py/.sql/.yml/.ps1   # el proyecto, comentado paso a paso
    ├── verificar.py|.ps1      # puerta del propio proyecto: 0 solo si todo pasa; sin red
    └── resultados/
        └── ejemplo-salida.txt # salida real de la ejecución, copiada tal cual
```

`<slug>` es el nombre del fichero de ficha sin `.md` (por ejemplo `p66-homelab-docker`).

## Comentado paso a paso

Cada bloque de código importante va precedido de estos comentarios, en este orden:

```python
# Paso 2 · Carga el CSV en bronze, sin transformar nada
# Por qué: bronze conserva el dato como llegó; tipar aquí escondería el error de origen.
# Salida esperada: "bronze: ventas 180 filas · sensores 240 filas"
# Si falla: "FileNotFoundError" → ejecuta desde la carpeta codigo/, no desde la raíz.
```

- **Qué** hace el bloque, en una línea.
- **Por qué** está ahí (la decisión, no la descripción del código).
- **Salida esperada**: el texto o el recuento que confirma que funcionó.
- **Si falla**: el error típico y la comprobación que lo resuelve.

No se comenta lo obvio (`# importa os`), pero sí todo lo que un lector tendría que deducir.

## Datos de ejemplo

`datos-ejemplo/` tiene que bastar para ejecutar el proyecto **sin red**: un JSON de una API, un CSV
recortado, un `compose.yml` inseguro de muestra… Si el proyecto también funciona contra la fuente real,
el README dice cómo pasar de los datos de ejemplo a la fuente real y qué licencia tiene esa fuente.

## La puerta del propio proyecto

`verificar.py` (o `.ps1`) comprueba el resultado **de verdad**, no la existencia de ficheros:
recuentos que cuadran, salidas que tienen la forma prometida, restauración que devuelve el mismo número
de filas, métricas que cumplen el criterio. Imprime una línea por comprobación y termina con
`RESULTADO: VERDE` (exit 0) o `RESULTADO: ROJO` (exit 1). Es la prueba que David ejecuta después del
README; el repositorio la ejecuta con `node tools/verificar-codigo-proyectos.mjs --ejecutar`.

## Mapa paso → lección

El README y la ficha llevan una tabla que une cada paso del código con la lección del temario que
explica sus conceptos. Usa los conceptos que ya existen (459 importados + 3 nuevos): por ejemplo
`../../conceptos/f04/apis-y-peticiones-http.md` o `../../conceptos/f03/pandas-fundamentos.md`. Los
enlaces tienen que resolver; un paso sin lección es un paso sin explicación.

## Requisitos

- `requirements.txt` con versiones mínimas, o un comentario si es solo biblioteca estándar.
- El README dice **cómo instalar** (`python -m pip install -r requirements.txt`), **cómo ejecutar** y
  **cómo verificar** (`python verificar.py`), en ese orden.
- Nada de claves ni secretos en el repositorio: `.env.example` y variables de entorno.
- Licencias de las dependencias principales anotadas en el README.
- Sin GitHub Actions: todo se comprueba en local.

## Lo que comprueba el repositorio

```powershell
node tools/verificar-codigo-proyectos.mjs            # estructura y compilación
node tools/verificar-codigo-proyectos.mjs --ejecutar # además ejecuta cada verificar.py
powershell tools/empaquetar-codigo.ps1 -Proyecto p66-homelab-docker   # regenera el ZIP
```

Comprueba: carpeta y ficheros obligatorios, datos de ejemplo, ZIP presente, `README.md` con instalación
y ejecución, comentarios de paso, la sección de la ficha con el código y al menos tres lecciones
enlazadas, y que todos los `.py` compilan. Con `--ejecutar` lanza además el `verificar.py` de cada
proyecto y exige exit 0.

## Estado (2026-11-07)

- **Con código y verificado: los 35 proyectos con ficha (35/35).** La puerta
  `node tools/verificar-codigo-proyectos.mjs --ejecutar` recorre los 35 (1.346 comprobaciones) y
  `tools/empaquetar-codigo.ps1 -Todos` mantiene los 35 ZIP.
- **Fuera de la cuenta:** P31 y P11 no tienen ficha por proyecto (solo ficha agrupada por dataset), así
  que no entran en el contrato hasta que se escriba su ficha; P65 es del portal (Codex) y no se toca.
- **Mantenimiento:** cualquier cambio en un proyecto pasa su `verificar.py`, la puerta completa y
  regenera su ZIP; el contrato no cambia.
- **ZIP autónomo:** al empaquetar, `tools/preparar-readme-zip.mjs` convierte en texto los enlaces del
  README que apuntan fuera del paquete (ficha, conceptos, datasets del repositorio). Los enlaces internos
  del paquete y las URLs se conservan: el ZIP se puede leer y ejecutar sin el repositorio.
- **Puerta del paquete:** `node tools/verificar-descargas.mjs --ejecutar` abre cada ZIP, comprueba que
  trae README, requisitos, datos de ejemplo y verificador, que el README no tiene enlaces muertos y que
  su `verificar.py` pasa **desde el ZIP extraído**. Hoy: 35/35 y 385 comprobaciones. Con
  `--carpeta <ruta>` verifica una carpeta plana de ZIP (por ejemplo, las copias servidas por el portal:
  31/31 y 344 comprobaciones, P65 incluido).

## Orden de valor para ir dando código

1. **Lote de guardados (P66–P70)**: ya tienen la lección escrita; el código es la pieza que falta.
2. **Datos e ingesta (P67, P42, P31, P41, P11)**: lo que David usa en el día a día.
3. **Limpieza y análisis (P36, P37, P39, P40, P49, P53)**.
4. **LLM y agentes (P70, P43–P46, P59)**.
5. **ML clásico y cuant (P38, P56, P61, P35, P48)**.
6. **Simulación y matemáticas (P54, P55, P57, P58, P60)**.

Cada proyecto que se dote de código debe pasar `tools/verificar-codigo-proyectos.mjs` completo antes de
darse por terminado.
