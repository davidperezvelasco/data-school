No he editado nada. El catálogo externo contiene 22 proyectos históricos; `sitio/proyectos.js` contiene **63, P11–P73**. El plan usa estos últimos. La implementación iría en `sitio/app.js` y `sitio/estilo.css`; `web/` se regenera.

1. **Tarjetas y jerarquía.** Mantener `<ol id="lista-proyectos">`, convirtiendo cada `<li>` en tarjeta. Orden visible: colección temática discreta; `tituloCorto || titulo` como h3; nivel y horas; `resumen`; entregable; hasta tres `herramientas`. CTA principal **«Ver proyecto»**; descarga secundaria únicamente si existe `p.paquete || window.PAQUETES[p.id]`, indicando tamaño. Mostrar el título completo cuando falte título corto, sin truncarlo. Reservar roles completos, temas enlazados, hitos, roadmap, rúbrica y criterio de terminado para la ficha.

2. **Seis colecciones editoriales.** Definir una constante `COLECCIONES_PROYECTOS` con clave, nombre, descripción e IDs ordenados: ninguna modificación del esquema de proyectos. La selección se fundamenta en `datos`, `ruta`, `roles`, `herramientas` y contenidos de `aprende`; los IDs fijan la curaduría, evitando búsquedas frágiles por palabras del título. Admitir solapamientos.

   | Colección | Criterio editorial e IDs |
   |---|---|
   | **Fórmula 1** | Telemetría, clasificación y frenadas: P11, P12, P13, P17, P18, P19, P42, P62, P63. |
   | **Otros deportes** | Datasets de fútbol, NBA, ciclismo y tenis: P20, P21, P23, P24, P32, P33, P34, P64, P69, P70. |
   | **Finanzas y mercados** | `ruta=quant` o `datos=cartera-acciones`: P14, P15, P16, P22, P25, P26, P49, P50, P51, P52, P53, P56, P57, P68. |
   | **Del dato al resultado** | `ruta=datos`: P11, P12, P17, P20, P27, P29, P31, P32, P35, P36, P39, P41, P42, P47, P62, P66, P67, P71, P72, P73. |
   | **Modelos e IA** | Rol de ingeniería de IA y dataset declarado: P18, P23, P30, P37, P38, P43, P44, P45, P46, P47, P48, P59, P61, P65. |
   | **Experimentar y simular** | Predicción energética, experimentación y simulaciones: P28, P40, P54, P55, P58, P60. |

   Colocarlas entre introducción y filtros como seis selectores compactos con descripción y recuento. Una colección activa como máximo, más «Todos». Cubren los 63 proyectos.

3. **Paginación.** Ampliar `filtroProyectos` con `coleccion: ""` y `pagina: 1`; tamaño constante 12. Secuencia única: colección → filtros → orden → `slice`. Colección, filtros u orden nuevos llevan a página 1. Validar página entera y limitarla al rango disponible. Mostrar «13–24 de 37», anterior, páginas y siguiente; ocultar navegación con cero o una página.

4. **Recuentos cruzados.** Cada opción cuenta proyectos que cumplen **todos los filtros excepto el de su propio grupo**, sustituyéndolo por esa opción. Incluir colección; excluir orden y paginación. «Todos» elimina únicamente esa dimensión. Ejemplo: con F1 + avanzado, cada rol cuenta sus proyectos avanzados de F1. Mantener opciones con cero visibles e inactivas; permitir quitar cualquier selección activa.

5. **URL y Atrás.** Serializar con `URLSearchParams` dentro del hash: `#/proyectos?coleccion=f1&nivel=avanzado&pagina=2`. Adaptar el enrutado de proyectos para separar consulta e ID. Cada cambio navega mediante hash; `hashchange` reconstruye el estado. Normalizar valores inválidos con `replaceState`. Conservar parámetros en enlaces a fichas y «Volver al catálogo». Guardar desplazamiento y elemento enfocado por entrada; evitar que el reinicio global de scroll/foco anule la restauración.

6. **Accesibilidad y móvil.** Botones con `aria-pressed`, grupos etiquetados, recuento en región estable `aria-live="polite"` y paginación `<nav>` con `aria-current="page"`. Conservar foco al filtrar; al paginar, enfocarlo en resultados. Controles de 44 px; una columna en móvil, dos en tableta y tres en escritorio. Filtros móviles desplegables con resumen de selecciones.

7. **CSS.** Añadir `.proyectos-rejilla`, `.proyecto-tarjeta`, `.proyecto-tarjeta-resumen`, `.proyecto-tarjeta-entregable`, `.proyecto-tarjeta-herramientas`, `.proyecto-tarjeta-acciones`, `.proyectos-colecciones`, `.proyectos-coleccion` y `.proyectos-paginacion`. Usar Grid, `minmax(0,1fr)` y acciones al pie. Reutilizar `.boton`, `.pastilla`, `.nota-pie`, `.estado-vacio`, filtros y variables existentes.

8. **Retirar y comprobar.** Quitar tabla duplicada de descargas, separadores de filas, `<br>`, mensajes «Sin temas enlazados» y reglas de ancho `78ch`. Verificar recuentos, límites 12/13, cero resultados, recarga, enlaces directos, Atrás/Adelante, teclado y 320 px.
