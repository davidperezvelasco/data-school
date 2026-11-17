**Veredictos: las cinco fichas y el porfolio necesitan MEJORAR.** Cada veredicto incluye su captura asociada. No he editado archivos.

La lectura es cómoda y hay hallazgos propios: mala calibración en F1, empates ignorados y ceros en taxis. La estructura repetida pesa menos que esos hallazgos, pero las incoherencias numéricas impiden aprobar.

**Finanzas — MEJORAR** · [finanzas.html](/F:/Proyectos/data-school/INFORMES/finanzas.html)

1. **Imprescindible.** En «98,41 € […] ahorra 18,65 € (16,4 %)», corregir la comparación: 98,41 − 82,24 = **16,17 €; 16,4 %**. Los 18,65 € corresponden a partir de 100,89 €. «18,5 % de esos 2 kWh» tampoco describe ese denominador. Unificar entradilla, conclusiones, KPI y gráfico.
2. **Imprescindible.** En «Reproducirlo», `mean_absolute_error(y, pred)` incluye entrenamiento con predicciones inicializadas a cero. Evaluar únicamente la prueba y regenerar cifras. Precisar también «92 días»: incluyen una hora del 1 de abril.
3. **Imprescindible.** En el SVG «Precio medio por hora del día», ordenar numéricamente las horas: aparecen «0h, 11h, 14h […] 2h». Añadir escala vertical; al mapa térmico, escala de color. Cambiar «Consumo uniforme» por «Perfil doméstico» y «factura» por «coste de energía simulado».

**F1 — MEJORAR** · [f1.html](/F:/Proyectos/data-school/INFORMES/f1.html)

4. **Imprescindible.** Sustituir «la posición de salida explica casi todo el podio» y «más variables solo añaden ruido» por conclusiones limitadas al experimento. Abrir con el hallazgo comprensible: **desde la pole hubo 81 % de podios; el modelo estimó 59 %**. Explicar log loss.
5. **Imprescindible.** Conciliar «prueba: temporadas 2014-2024» con el código `temporada >= 2014` y los datos hasta 2026. Añadir porcentajes al eje vertical del gráfico de podios.

**Fútbol — MEJORAR** · [futbol.html](/F:/Proyectos/data-school/INFORMES/futbol.html)

6. **Imprescindible.** En la entradilla, explicar qué significa «6,3 % mejor»: reducción del error probabilístico, no aumento equivalente de aciertos. «El intervalo no toca el cero» debe mostrar el intervalo **[−0,0719; −0,0463]**, su nivel y procedimiento.
7. **Imprescindible.** Sustituir «porque reparte esa probabilidad entre local y visitante»: el empate nunca obtiene la probabilidad máxima; eso no significa que reciba probabilidad cero.
8. **Opcional.** El SVG «Log loss por método» repite la tabla. Sustituirlo por resultados por temporada o visualización del fallo con empates.

**Airbnb — MEJORAR** · [airbnb-madrid.html](/F:/Proyectos/data-school/INFORMES/airbnb-madrid.html)

9. **Imprescindible.** El SVG «Dónde está caro y dónde hay oferta» necesita escalas numéricas de color y tamaño, y referencias geográficas. Actualmente no permite localizar Salamanca ni interpretar precios.
10. **Opcional.** Cambiar «el modelo añade un 30 %» por «reduce el error medio un 30 %».

**Taxis — MEJORAR** · [taxis-nyc.html](/F:/Proyectos/data-school/INFORMES/taxis-nyc.html)

11. **Imprescindible.** Conciliar «261 zonas × 8.784 horas» con 2.248.776 celdas: corresponden a **8.616 horas**, tras retirar 168 horas iniciales. Distinguir panel completo y panel utilizable.
12. **Imprescindible.** «Sobre una demanda media de 18,0 […] error del 18,0 %» mezcla agregaciones. Identificar el 18 % como promedio del error relativo entre cortes.

**Porfolio — MEJORAR** · [app.js](/F:/Proyectos/ProyectoServidor/aprender/sitio/app.js:10051)

13. **Imprescindible.** Corregir «datos sintéticos», actualizar «18 % de ahorro realista» y «0,2535 de log loss»; eliminar la duplicación entre «Cinco proyectos» y «Proyectos de datos con ficha».
14. **Imprescindible.** En las tarjetas, sustituir métodos como «Logística frente a boosting» por motivos para elegir: ahorro doméstico, probabilidades deportivas, vivienda o movilidad. Añadir una recomendación inicial para lectores sin conocimientos técnicos.
