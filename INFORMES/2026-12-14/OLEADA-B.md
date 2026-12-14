# Oleada B — puertas en verde y cimientos v2 (14/12/2026)

Enjambre: 4 constructores + Flash (contenido/cifras) + Neón (tokens/contraste) + síntesis.
Verificación propia de cada puerta antes de integrar; los veredictos de abajo son corridas mías,
no citas de los agentes.

## Puertas (aprender, commit `2dae1ca`, sin push)

- `test:estados` **37/37 en verde**. El fallo que Flash citaba de logs HF-1 (timeout en filtro
  `area=datos`) era anterior al arreglo: los filtros viven en un `<details>` cerrado y la puerta
  ahora lo abre por DOM antes de pulsar. Contradicción dirimida a favor del 37/37 con corrida propia.
- `test:interfaz` **21/21 en verde**, sin crash. Blindaje anti-`TypeError` en
  `_comprobar-interfaz-espaciado.mjs`: lo que falta falla en vez de abortar la tanda.
- Seguimiento del rediseño, verificado contra `sitio/app.js` (no debilitamiento):
  H2 «Elige uno y empieza», `.proyecto-tarjeta-meta`, `.proyectos-rejilla#paginacion`,
  conteos por `.proyectos-cuenta`/`.proyectos-intro`, `despues === antes` con paginado.
- `test:tipografia` 65/70 y `test:usabilidad` 119/132: byte-idénticos con y sin nuestro diff
  (probado con stash). Previos, fuera de nuestro alcance.
- Discrepancia abierta no investigada: tipografía 65/70 (dic) frente a 70/70 (nov, ESTADO-AGENTE).

## Cimientos v2 (data-school, carpeta nueva `v2-cimientos/`)

- `tokens.css` byte-idéntico a `MAQUETAS/tokens.css` (SHA256 `1512C735…ACEDE`).
- `router.js`: 10 rutas del ap. 4 de la spec, `resolver()` + `hojaDeVista()`, sin dependencias.
- `CONTRATOS.md` + 10 hojas en `vistas/` (solo andamiaje con `var(--*)`, sin fetch/SQL/Pyodide/innerHTML).
- Neón: 18/18 contrastes coinciden (texto mín 4,73, control mín 3,48), 0 colores fijos.
- Ola 1 sin construir, por contrato: pendiente de tu visto bueno a las maquetas.

## Cifras y despliegue

- `cifras.py` en vivo: 464 archivo / 464 producto / 462 con evidencia (2 conceptuales sin bloques).
- Demo `data-school-site@e339b45`, Pages deploy=success, HTTP 200 en `/`, `/casos/pvpc-luz.html`
  y `/casos/finanzas.html` (redirección). Verificado tras publicar.
