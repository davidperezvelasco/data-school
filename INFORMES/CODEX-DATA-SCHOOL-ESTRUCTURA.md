**Data School necesita orientar el estudio y mostrar resultados antes de pedir que el usuario explore el catálogo.** Revisé los archivos indicados y las fichas, sin modificar nada.

El código actual confirma tres problemas: muestra los 63 proyectos de una vez; «relevancia» conserva el orden del catálogo; los recuentos de filtros no consideran las demás selecciones. Además, hay divergencias de contenido: `CATALOGO.md` conserva 22 proyectos y 8 laboratorios; P67 es «Lakehouse local» en las fichas y «Embudo de activación» en el catálogo vivo. Antes de conectar pantallas hay que resolver esas identidades.

1. **Arquitectura de información**

   Hoy conviven Temario, Plan, Rutas e Índice de aprendizaje; Proyectos, Portfolio, Paneles y Proyectos estrella; además de laboratorios, experimentos, búsqueda, glosario y herramientas personales. Existen piezas útiles, pero sus nombres y entradas compiten.

   Propongo esta jerarquía principal:

   - **Inicio:** explicación breve, «Empezar a estudiar» y «Continuar».
   - **Estudiar:** Rutas → Módulos → Lecciones; Temario completo como vista alternativa. Glosario dentro de esta sección.
   - **Practicar:** Proyectos → Colecciones → Ficha de proyecto; Laboratorios como segunda pestaña.
   - **Casos resueltos:** historias con pregunta, proceso, visualización, conclusión y límites; incorporar aquí Paneles y Proyectos estrella.
   - **Datos:** conjuntos disponibles → ficha del dataset → actividades relacionadas.
   - **Mi estudio:** sesión actual, repasos, progreso, notas y dudas.

   Plan pasa a ser una herramienta de Mi estudio; `#/aprender` se integra en Practicar. Portfolio/CV queda en «Sobre David». Conservar enlaces antiguos mediante redirecciones. El árbol lateral de conceptos aparece en Estudiar; cada sección necesita su propia navegación contextual.

2. **Página «Proyectos»: elegir algo que construir**

   Entrada con tres bloques: **«Empieza por aquí»**, con tres proyectos seleccionados; **«Explora por objetivo»**; **«Todos los proyectos»**, con búsqueda y resultados paginados.

   Colecciones propuestas: «Limpiar y transformar datos», «Construir pipelines fiables», «Analizar y comunicar», «Predecir y evaluar», «Crear aplicaciones con IA» y «Simular y medir riesgo». F1, fútbol y finanzas funcionan como intereses transversales. Una colección debe explicar su progresión: por ejemplo, P11 prepara telemetría y P12 construye el panel.

   Filtros que ayudan a decidir: **competencia**, **nivel**, **dedicación total** —hasta 8 h, 9–16 h, más de 16 h— y **herramienta**. En «Más filtros»: dominio, datos reales/sintéticos y disponibilidad del material. El rol profesional puede ofrecer una selección inicial; «Datos/Ciencia/Quant» resulta demasiado amplio como filtro principal.

   Los recuentos se recalculan combinando filtros; selección, página y búsqueda quedan en la URL. Mostrar filtros activos, «Limpiar» y una salida útil cuando no hay resultados. Sustituir «relevancia» por «Selección recomendada», con criterio editorial explícito.

   Cada **Tarjeta de proyecto** muestra: título comprensible, pregunta en una línea, entregable, nivel, horas estimadas, dos competencias, herramienta principal y procedencia del dato. Añadir una pequeña vista del resultado —panel, gráfico o diagrama— cuando exista. Acción principal: **«Ver proyecto»**; descarga secundaria.

   Ejemplo: **«De 380 partidos a un modelo en estrella»**; «Construye una tabla que permita calcular puntos sin perder partidos»; intermedio · 8 h · SQL/modelado · datos sintéticos; miniatura del esquema.

   Mostrar **12 resultados por página**, con total y paginación. En escritorio, dos o tres columnas; en móvil, una. Retirar la tabla completa de descargas del comienzo.

3. **Enlazar el aprendizaje mediante tareas**

   La **Ficha de proyecto** abre con pregunta, resultado esperado y requisitos. Después: «Prepárate», «Constrúyelo», «Compruébalo» y «Amplía». Reutilizar los pasos, entregables y rúbricas que ya contienen las fichas.

   Cada paso enlaza una lección explicando su utilidad: «Aprende joins para unir vueltas y pilotos sin multiplicar filas». La lección devuelve al paso exacto del proyecto. Ya existen relaciones concepto↔proyecto: deben ganar contexto y continuidad.

   La **Ficha de dataset** muestra muestra, columnas, unidades, origen, licencia, limitaciones y preguntas posibles; después, proyectos que lo utilizan.

   El **Caso resuelto** ofrece «Reproducir este análisis» cuando exista una práctica equivalente. Compartir dataset no basta para declarar equivalencia. Las relaciones deben identificar versiones y distinguir requisito, aplicación y ampliación.

4. **Tres alternativas de portada**

   - **Por itinerario:** «Quiero analizar datos / construir sistemas / desarrollar modelos». Orienta bien a principiantes; exige mantener recorridos coherentes.
   - **Por problema:** «¿Por qué abandonan los clientes?» o «¿Cómo evito cargas duplicadas?», con resultados visibles. Despierta interés; necesita explicar requisitos.
   - **Por sesión:** «Tengo 20 minutos», continuar y repasar. Favorece volver; necesita una entrada clara para quien llega por primera vez.

   **Recomiendo itinerarios para la primera visita y sesión para quien vuelve**, con un caso resuelto como muestra del trabajo.

5. **Plan por fases**

   **Esta semana:** conciliar identificadores y fuentes; seleccionar seis proyectos de entrada; simplificar navegación; construir tarjetas, búsqueda local, paginación y filtros con los metadatos existentes; mejorar tres fichas representativas. Comprobar en móvil y escritorio que se puede elegir, entender requisitos y empezar.

   **Siguientes semanas:** clasificar competencias, revisar horas y requisitos, preparar vistas de resultados y enlazar lecciones, pasos y datasets.

   **Más adelante:** integrar sesiones y progreso de proyectos con evidencias de entrega. Validar con usuarios si encuentran una práctica adecuada y entienden qué deben producir; medir esos recorridos además de las descargas.
