1. **No veo problemas graves de jerarquía ni de distribución móvil en las capturas.** La paginación queda fuera de ellas. Sí detecto una incoherencia en el código: al filtrar por nivel, «Todos (63)» mantiene el total global, aunque las colecciones y los resultados muestran cantidades filtradas. Puede inducir a error.

2. **Tres comprobaciones en navegador:**

   - **Filtros y recuentos:** desde el catálogo limpio, selecciona «Fórmula 1»: deben salir **1–9 de 9**, sin paginación. Añade nivel «intermedio»: deben quedar **3 proyectos: P11, P12 y P13**. Al pulsar «Todos» de colecciones, conservando ese nivel, deben aparecer **1–12 de 27**; su etiqueta debería indicar **Todos (27)**.
   - **Paginación y navegación:** sin filtros, comprueba **1–12 de 63**, con «Anterior» desactivado; página 2: **13–24 de 63**; página 6: **61–63 de 63**, tres tarjetas y «Siguiente» desactivado. Recargar y usar Atrás deben recuperar la página correspondiente.
   - **Móvil a 390 y 320 px:** abre filtros, desplaza sus opciones y llega al final del catálogo. Deben poder alcanzarse todos los controles, sin desbordamiento horizontal de la página; la última descarga y la paginación deben quedar accesibles por encima de la barra inferior. Abre una ficha y descarga su ZIP: ambos deben funcionar.

3. **Cambiaría el recuento de «Todos» antes de publicarla.** Con esa corrección y las tres comprobaciones superadas, aprobaría esta página. No he editado nada ni ejecutado esos recorridos en navegador.
