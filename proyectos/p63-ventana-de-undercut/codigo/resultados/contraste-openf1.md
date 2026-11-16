# Contraste con OpenF1 y Jolpica F1 (documentado, no ejecutado)

- OpenF1: <https://api.openf1.org/v1/>. Sin clave. Uso educativo, aprendizaje personal,
  investigación y afición no comercial; OpenF1 declara no reclamar la propiedad de los datos
  de F1. Consulta prevista: `/v1/pit` (paradas) y `/v1/laps` (vueltas) de una carrera.
- Jolpica F1: <https://api.jolpi.ca/ergast/f1/>. Sin clave. Datos bajo CC BY-NC-SA 4.0
  (uso no comercial, atribución y compartir igual); código del proyecto Apache-2.0.
  Consulta prevista: resultado de carrera y paradas por piloto.
- Qué se compara: que la pérdida en boxes esté en el orden de 20-25 s y que las paradas
  reales caigan en la ventana calculada.
- Qué no: el CSV es sintético, con una parada por piloto y sin tráfico; el contraste es
  orientativo y no invalida ni confirma la ventana vuelta a vuelta.
