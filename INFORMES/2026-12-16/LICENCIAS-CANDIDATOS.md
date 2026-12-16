# Licencias de los 4 candidatos de guardados (2026-12-16)

Alcance: cerrar el punto 10 de `BACKLOG.md` y D-040 con lectura de términos/licencia, sin dar de alta ningún dato ni API sin base clara. Fuentes consultadas el 2026-12-16; el catálogo de guardados queda sin entradas `propuesta:`.

| i | Candidato | Evidencia leída | Decisión |
|---|---|---|---|
| 42 | Leyes españolas en GitHub (`https://github.com/leyabierta/leyes`) | Repositorio `leyabierta/leyes` (rama `main`): la raíz solo contiene directorios (`es/`, `es-<CCAA>/`, `.github/`), sin `README`, `LICENSE`, `COPYING` ni aviso legal; la página del repo no declara licencia. Los textos legales oficiales del BOE son públicos, pero la compilación Markdown del repo no declara licencia de reutilización | **Solo enlace; no alta como dataset/API.** No se copia la compilación sin licencia. Si se necesita el dato, se parte del BOE oficial con su propia ficha. |
| 200 | DeepSeek API (`https://cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html`) | Términos de Open Platform, versión 22/04/2026 (efectiva 29/04/2026): el desarrollador conserva sus entradas y se le asignan las salidas; puede usarlas para fines amplios, incluido entrenar otros modelos (4.2); la clave no debe exponerse en cliente (2.2); servicio de pago (6) y ley de China continental (10) | **API verificada solo con clave en servidor y coste.** No se da de alta en proyectos guiados sin backend ni se usa en la demo pública; no es un dataset. |
| 283 | FBref (`https://www.sports-reference.com/termsofuse.html`) | Sports Reference Terms of Use, sección 5: se permite compartir datos de páginas individuales con atribución, pero se prohíbe usar el contenido para crear una base de datos/archivo sustituto o competidor (5.10) y para entrenar, afinar o instruir modelos de IA (5.11); el acceso automatizado sin permiso expreso está restringido (5.9). La página bloquea la lectura directa con Cloudflare (403); texto leído a través de `r.jina.ai/https://www.sports-reference.com/termsofuse.html` | **Solo enlace con atribución; no alta como dataset/API.** Sin API abierta y sin permiso de redistribución/entrenamiento. |
| 312 | NVIDIA NIM (`https://build.nvidia.com/`, `https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-software-license-agreement/`) | `build.nvidia.com`: modelos gratuitos para prototipar con límite de peticiones (40 RPM en la mayoría, sin facturación por token), despliegue aparte; el uso se rige por los acuerdos de NVIDIA. El NVIDIA Software License Agreement es una licencia enterprise/trial, no open source, con restricciones de redistribución y de uso para productos competidores; los modelos tienen licencias propias | **Solo enlace con cuenta y términos; no alta como API abierta.** Requiere clave y aceptar términos; no apto para proyectos guiados sin secreto ni para copiar modelos. |

## Cambios aplicados

- `proyectos/guardados-clasificacion.json`: las 4 entradas `propuesta:` pasan a su destino cerrado (`enlace:` o `api-verificada:`) con nota de la evidencia; quedan **0** propuestas pendientes.
- `DECISIONES.md`: nueva **D-056** con la decisión y el motivo.
- `BACKLOG.md`: punto 10 marcado como hecho (pendiente de reflejar en la próxima edición del backlog).

## Límites

- Es lectura documental de términos, no asesoría jurídica. Los términos pueden cambiar; la fecha de lectura es 2026-12-16.
- No se ha clonado, copiado ni empaquetado contenido de ninguno de los cuatro candidatos.
