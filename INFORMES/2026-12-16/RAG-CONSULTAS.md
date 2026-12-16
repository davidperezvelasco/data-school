# Consultas al RAG de Inforepositorios (2026-12-16)

Herramienta: `python F:\Inforepositorios\consultar.py "<necesidad>" -n 5 --json` (solo lectura; el índice avisó de que el catálogo cambió después de construirlo, así que los resultados son instantánea de la fecha). Los candidatos son evidencia documental, no código probado; no se ha clonado ni copiado nada.

| Necesidad | Resultados útiles | Lectura |
|---|---|---|
| Ejecutar Python/Pyodide en navegador, diferido en worker | Sin coincidencia directa de Pyodide; solo `academa-labs/manimgx` (MIT) menciona Pyodide de pasada y no es un ejecutor | El RAG no cubre el intérprete; la implementación de `sitio/v2/python/` se guió por la documentación oficial de Pyodide y se probó en navegador real (`print(2 + 2)` → `4`) |
| Repetición espaciada local, SM-2, tarjetas | `ankitects/anki` (AGPL-3.0), `nagisanzenin/engram` (MIT, FSRS), `shaankhosla/repeater` (Apache-2.0), `HKUDS/DeepTutor` (Apache-2.0) | Referencias para el repaso local; la implementación de Data School es propia (SM-2 en `sitio/v2/vistas/leccion.js`) y no incorpora código de esos repos |
| Homelab, VPN, redes privadas | `netbirdio/netbird` (AGPL-3.0), `tailscale/tailscale` (BSD-3-Clause), `wg-easy/wg-easy` (AGPL-3.0), `Pouzor/homelable` (MIT) | Útiles para los borradores de `redes-privadas-y-vpn` y `exponer-un-homelab` como referencias de herramientas; los conceptos no dependen de ellas |
| Dorking, exposición de ficheros, directory listing | `MkThingsHQ/mkdirs` (Apache-2.0), `interplains/zero-breach` (Apache-2.0), `gtsteffaniak/filebrowser` (Apache-2.0), `agberohq/keeper` (MIT) | Contexto para el borrador de `dorking-y-exposicion-de-ficheros`; el concepto es defensivo y usa un inventario simulado propio |
| Búsqueda de texto completo local en sitio estático | `SpeakingOfBrad/BIGWORDS.PAGE` (MIT), `elstongun/leviathan` (Apache-2.0) | No se incorporan: la búsqueda de `#/buscar` usa el índice propio `datos/busqueda.js` y carga diferida al enfocar |
| Leyes españolas versionadas en GitHub | `ctresb/leis` (MIT, legislación de Brasil, no de España) y el guardado de origen | Sin candidato español en el catálogo; la comprobación del repo real `leyabierta/leyes` se hizo fuera del RAG (ver `LICENCIAS-CANDIDATOS.md`) |

## Conclusión

El RAG sirvió sobre todo para contrastar herramientas y evitar inventar referencias en los temas de homelab, VPN y repaso. Para Pyodide y la búsqueda local no había candidato aplicable; se declara en vez de forzar una recomendación.
