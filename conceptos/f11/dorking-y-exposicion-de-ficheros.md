---
id: dorking-y-exposicion-de-ficheros
titulo: Dorking y exposición de ficheros
fase: 11
nivel: intermedio
rutas: [de, alg]
prerequisitos: [exponer-un-homelab, seguridad-owasp]
tags: [seguridad, exposicion, auditoria, ficheros]
resumen: Cómo aparecen tus ficheros en un buscador (listados, copias y .env servidos) y cómo auditar tu propio árbol antes de publicar.
fuentes: ["Koster y otros (2022), 'Robots Exclusion Protocol', RFC 9309", "OWASP Foundation, 'OWASP Top 10' (documentacion oficial)"]
---

## En una frase

Un buscador no hackea nada: indexa lo que tu servidor ya sirve, y si un `.env`, una carpeta
`.git` o un volcado `.sql` quedaron bajo la raíz web, acaban en el índice sin que nadie haya
«entrado» en tu sistema.

## La idea

Esto no es un manual de búsqueda ofensiva contra sistemas ajenos. Es lo contrario: entender
qué ve un buscador de **tus** servicios para que no vea lo que no debe. El fenómeno tiene
nombre propio en divulgación —*dorking*: usar consultas muy concretas en un buscador para
encontrar ficheros expuestos—, y su interés defensivo es incómodo pero claro: lo que un
buscador encuentra, lo encuentra cualquiera, gratis y sin hacer ruido en tus registros.

**Cómo se expone un fichero sin darse cuenta.** Casi nunca es un ataque: es una ruta mal puesta.

- **El directorio se sirve tal cual.** Si una carpeta bajo la raíz web no tiene página de
  índice, algunos servidores listan su contenido (*directory listing*). El visitante ve los
  nombres, y los nombres ya cuentan la mitad de la historia.
- **La copia se quedó junto al original.** `memoria.pdf.bak`, `copia-seguridad.sql` o el
  `config.php.old` de hace dos años viven en la misma carpeta que la web, y se sirven igual.
- **El repositorio va dentro.** Publicar la carpeta del proyecto incluye `.git/`: historial
  completo, con los secretos que se borraron en commits posteriores todavía legibles en el
  diff ([[secretos-y-configuracion]]).
- **La configuración va donde se sirve.** Un `.env` bajo la raíz web es una credencial
  publicada con URL propia. No hace falta descargarla «a lo bruto»: basta con que el servidor
  la entregue como fichero estático.

**Por qué `robots.txt` no te salva.** El fichero `robots.txt` (RFC 9309) pide a los robots
que no indexen rutas: es una convención cortés, no un control de acceso. Quien no respeta la
convención entra igual, y un buscador puede indexar la URL aunque no lea el contenido si otros
enlazan a ella. Sirve para ahorrar rastreo en lo público; para lo privado, la defensa es que el
fichero **no se sirva**: fuera de la raíz web, tras autenticación o negado en el proxy
([[exponer-un-homelab]]).

**La auditoría defensiva, en tres pasos.** Este concepto la enseña sobre tu propio inventario,
sin tocar redes ajenas:

1. **Inventario.** Lista qué rutas sirve cada servicio público (tu raíz web, tus contenedores).
2. **Clasificación.** Marca patrones sensibles: secretos (`.env`, `.git/`, claves),
   volcados y copias (`.sql`, `.bak`) y lo que es público de verdad. El primer bloque lo hace
   sobre una lista simulada.
3. **Intersección.** Un hallazgo es «servible sin autenticación **y** con patrón sensible»:
   un `.sql` fuera de la raíz web es un problema de orden; dentro y sin clave, es una fuga.
   El segundo bloque lo expresa en SQL con DuckDB, la misma pregunta que harías sobre tu
   inventario real.

El resto es rutina: el secreto publicado se **rota** primero y se mueve después
([[secretos-y-configuracion]]), la copia se borra o se mueve fuera de la raíz, y el listado se
desactiva en la configuración del servidor web que sirva tu casa.

## Definición formal

**Hallazgo.** Para cada ruta `r` del inventario:

:::formula
hallazgo(r) ⇔ servible_sin_auth(r) ∧ patrón_sensible(r)
:::

:::parametros
| Símbolo | Qué es | Unidades | Si pasa… |
| --- | --- | --- | --- |
| `servible_sin_auth` | La ruta está bajo la raíz web y no exige clave | presente/ausente | Solo es corregible moviendo el fichero, autenticando la ruta o negándola en el proxy; borrarla del índice del buscador no la despublica |
| `patrón_sensible` | La ruta casa con `.env`, `.git/`, `.sql`, `.bak`, claves… | presente/ausente | Sin patrón, publicar una foto o un JS es lo esperado; con patrón, cada visita anónima es una entrega |
| `robots.txt` | Petición cortés de no indexar (RFC 9309) | presente/ausente | No cambia ninguna de las dos condiciones: un robot obediente no indexa, pero la ruta sigue servible |
:::

## Ejemplo

Nueve rutas simuladas bajo una raíz web: la portada, un JS, un `.env` de ejemplo y de verdad,
el historial Git, un volcado, una copia `.bak`, una clave y una foto.

- **Clasificación:** 3 SECRETOS, 2 SENSIBLES y 4 PUBLICABLES (incluido `.env.example` sin
  credenciales reales, que el patrón exige a final de cadena).
- **5 de 9 rutas a mover o proteger.** La mitad del árbol «publicable» a primera vista no
  debía estar bajo la raíz web en absoluto.
- El detalle que separa el ejemplo del susto: `.env.example` es PUBLICABLE porque no casa
  `\.env$`; en cuanto le añades credenciales reales deja de ser un ejemplo y pasa a SECRETO.

## Código

```python verificable
import re

# Auditoria de tu propio arbol: clasifica cada ruta simulada segun lo
# que revelaria si acabara servida por la web. No toca la red ni lee
# ningun disco: trabaja sobre la lista, como haria un inventario previo.

REGLAS = [
    (re.compile(r"(^|/)\.env$"), "SECRETO",
     "configuracion con credenciales: fuera de la raiz web"),
    (re.compile(r"(^|/)\.git(/|$)"), "SECRETO",
     "historial completo del repo (incluye secretos borrados)"),
    (re.compile(r"\.(sql|dump)$"), "SENSIBLE",
     "volcado de base de datos: datos y estructura"),
    (re.compile(r"\.(bak|old|orig|swp)$"), "SENSIBLE",
     "copia de trabajo olvidada junto al fichero bueno"),
    (re.compile(r"\.(key|pem|p12)$"), "SECRETO",
     "clave privada: rotarla es lo primero si se publico"),
]

rutas = [
    "index.html",
    "assets/app.js",
    "assets/.env",
    ".git/config",
    "copia-seguridad.sql",
    "informes/memoria.pdf.bak",
    "certificados-locales/clave.key",
    "foto-vacaciones.jpg",
    ".env.example",
]


def riesgo(ruta):
    """(nivel, motivo): PUBLICABLE si ninguna regla casa con la ruta."""
    for patron, nivel, motivo in REGLAS:
        if patron.search(ruta):
            return nivel, motivo
    return "PUBLICABLE", "sin patron sensible"


orden = {"SECRETO": 0, "SENSIBLE": 1, "PUBLICABLE": 2}
for ruta in sorted(rutas, key=lambda r: orden[riesgo(r)[0]]):
    nivel, motivo = riesgo(ruta)
    print(f"{nivel:10} {ruta:32} {motivo}")

hallazgos = sum(riesgo(r)[0] != "PUBLICABLE" for r in rutas)
print("rutas a mover o proteger:", hallazgos, "de", len(rutas))
```

:::claves
- El patrón `\.env$` exige final de cadena: `assets/.env` casa, pero `.env.example` no, y por
  eso sale PUBLICABLE. Es intencionado —una plantilla sin credenciales puede publicarse—, pero
  ojo: en cuanto la rellenes con valores reales deja de ser plantilla sin cambiar de nombre.
- `(^|/)` delante de `\.env` y `\.git` evita casar un fichero llamado `mi.env` a secas si no
  está anidado igual: la convención buscada es «fichero oculto de configuración», no cualquier
  sufijo. A cambio, una regla así es una **lista de patrones conocidos**, no una prueba de que
  el resto sea seguro: lo sensible con otro nombre pasa invisible.
- `sorted(..., key=...)` llama a `riesgo(r)` dos veces por ruta (en la clave y en el cuerpo):
  en nueve rutas da igual; en un árbol de cien mil, calcula la clasificación una vez y ordena
  pares `(nivel, ruta)`.
- `sum(... != "PUBLICABLE")` cuenta todo lo que no es publicable, secretos y sensibles
  juntos. Para el informe importa separarlos: lo secreto se rota, lo sensible se mueve.
:::

```python verificable
import duckdb

# El mismo inventario, ahora como tabla: un buscador (o un curioso) solo
# ve lo que esta bajo la raiz web y sin autenticacion. La consulta caza
# justo intersectando esas dos condiciones con los patrones sensibles.
con = duckdb.connect(":memory:")
con.execute("""
    CREATE TABLE inventario (
        ruta TEXT, bytes BIGINT, en_webroot BOOLEAN, con_auth BOOLEAN
    )
""")
con.executemany("INSERT INTO inventario VALUES (?, ?, ?, ?)", [
    ("index.html", 12000, True, False),
    ("assets/app.js", 84000, True, False),
    ("assets/.env", 340, True, False),
    (".git/config", 512, True, False),
    ("copia.sql", 204800, True, False),
    ("privado/memoria.pdf.bak", 99100, True, False),
    ("clave.key", 1700, True, True),
    ("secreto-fuera.sql", 5000, False, False),
])

# Hallazgo = servible sin clave Y con patron sensible a la vista.
fila = con.execute("""
    SELECT count(*) FROM inventario
    WHERE en_webroot AND NOT con_auth AND (
        ruta LIKE '%.env' OR ruta LIKE '.git/%' OR ruta LIKE '%/.git/%'
        OR ruta LIKE '%.sql' OR ruta LIKE '%.bak' OR ruta LIKE '%.key')
""").fetchone()[0]
print("hallazgos servibles sin autenticacion:", fila)

for ruta, nbytes in con.execute("""
    SELECT ruta, bytes FROM inventario
    WHERE en_webroot AND NOT con_auth AND (
        ruta LIKE '%.env' OR ruta LIKE '.git/%' OR ruta LIKE '%/.git/%')
    ORDER BY ruta
""").fetchall():
    print(f"  SECRETO  {ruta:24} {nbytes} bytes")
```

:::claves
- La consulta es la definición formal escrita en SQL: `en_webroot AND NOT con_auth` (servible
  sin clave) **y** el paréntesis de patrones. Fuera una sola condición y el recuento mezcla
  cosas distintas: `index.html` está servible sin clave y es correcto que lo esté.
- `clave.key` no sale en los hallazgos porque `con_auth` es verdadero, pero **sigue mal puesta**:
  una clave privada bajo la raíz web, aunque pida clave, depende de que esa puerta no falle. El
  informe correcto la movería igual; la consulta mide exposición inmediata, no buen orden.
- `.env` casa con `LIKE '%.env'`, pero `%.env` también casaría `copia.env` si existiera: el
  patrón SQL es más ancho que el regex del bloque anterior. En tu auditoría real, afina con el
  separador (`%/\.env` no existe en SQL: se usa `ruta = '.env' OR ruta LIKE '%/.env'`).
- `fetchone()[0]` toma la primera columna del único registro del `count(*)`. Si la consulta
  dejara de ser un agregado, el `[0]` escondería el resto sin avisar.
:::

## Errores típicos

- **Publicar la carpeta del proyecto entera.** El servidor web sirve lo que encuentra bajo su
  raíz, incluido `.git/`, `.env` y las copias. La raíz web se construye con lo publicable, no
  se apunta al proyecto y se reza.
- **Confiar en `robots.txt` como si fuera un candado.** Es una petición cortés (RFC 9309):
  quien no la respeta entra igual, y la URL puede indexarse enlazada desde otro sitio. Lo
  privado no se sirve, no se «pide que no se mire».
- **Dejar la copia junto al original.** `informe.pdf.bak` se crea «por si acaso» y se queda
  para siempre en la carpeta pública. Las copias viven fuera de la raíz web, con su propia
  retención ([[copias-de-seguridad-y-recuperacion]]).
- **Buscar solo en la página principal.** El listado de un subdirectorio (`/informes/`) expone
  nombres sin que la portada enseñe nada. La auditoría recorre el árbol servido, no solo la
  raíz.
- **Rotar tarde.** Si un `.env` estuvo servido, se considera publicado aunque «nadie lo haya
  descargado»: no hay forma de saberlo. Se rota la credencial primero y se mueve el fichero
  después ([[secretos-y-configuracion]]).
- **Quedarse con el informe de patrones conocidos.** Las reglas cazan lo habitual (`.env`,
  `.git`, `.sql`, `.bak`); un volcado con otro nombre (`datos.bin`) pasa como PUBLICABLE. El
  inventario bueno combina patrones con revisión de qué carpeta sirve cada cosa.

## Comprueba que lo sabes

:::practica
enunciado: Tu web sirve la carpeta del proyecto. Bajo /informes/ aparece memoria.pdf.bak, y en la raíz quedó .env tras una prueba. Nadie ha entrado «hackeando» nada. Explica cómo han quedado expuestos, qué busca un buscador en este caso, y el orden correcto de reparación.
pista: Separa «quién lo publicó» de «quién lo encuentra». La reparación empieza por lo que ya no se puede des-ver.
solucion: Nadie forzó nada: ambos ficheros quedaron bajo la raíz web y el servidor los entrega como estáticos (y un directorio sin índice puede incluso listar sus nombres). Un buscador los indexa porque están servidos sin clave, y consultas por patrón de fichero los encuentran sin tocar tus registros. Orden: primero rotar la credencial del .env y asumirla publicada, después sacar ambos ficheros de la raíz web (y desactivar el listado), y por último pedir la desindexación como limpieza, no como defensa ([[secretos-y-configuracion]]).
:::

:::quiz
p: Añades /privado/ a robots.txt y das el problema por resuelto. ¿Qué sigue expuesto?
o: Nada: robots.txt impide el acceso a esa ruta
o: La ruta sigue servible sin clave para cualquiera que la pida directamente; robots.txt solo pide no indexar
o: Solo el contenido, pero no los nombres de fichero
a: 2
e: `robots.txt` (RFC 9309) es una convención para rastreadores obedientes: no deniega ninguna petición. La defensa es no servir el fichero (fuera de la raíz web, con autenticación o negado en el proxy), como exige la conjunción de la definición formal.
:::

:::quiz
p: En el inventario, `.env.example` sale PUBLICABLE y `assets/.env` sale SECRETO. ¿Qué distancia hay entre ambos?
o: Ninguna: los dos son igual de seguros
o: `.env.example` está protegido por robots.txt
o: El patrón exige `.env` a final de cadena: la plantilla sin credenciales puede publicarse; con valores reales ya no sería plantilla
a: 3
e: `\.env$` casa el fichero de configuración real y deja fuera la plantilla. La frontera es el contenido: rellena la plantilla con una clave verdadera y el mismo nombre pasa a exponerla.
:::

:::quiz
p: `clave.key` está bajo la raíz web pero exige autenticación, así que no sale como hallazgo inmediato. ¿Debe moverse igualmente?
o: No: con autenticación delante ya es seguro del todo
o: Sí: una clave privada no pertenece a la raíz web; la autenticación es una sola puerta y si falla, la clave sale
o: Solo si además aparece en robots.txt
a: 2
e: La consulta mide exposición inmediata («servible sin clave»), pero el buen orden no pone secretos tras una única puerta en la carpeta pública. La clave vive fuera de lo servible, con rotación y mínimo privilegio ([[secretos-y-configuracion]]); la puerta es defensa extra, no el patrón.
:::

:::aviso
Audita lo tuyo, con permiso y sin tocar lo ajeno. Este concepto enseña a encontrar tus
propios ficheros expuestos en tu inventario; usar buscadores para sondear sistemas de terceros
sin autorización es otra cosa, y no es lo que se practica aquí
([[seguridad-owasp]]).
:::

