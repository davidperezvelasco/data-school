-- Fútbol · local vs visitante por categoría y por temporada.
with partidos as (
  select ce.categoria, s.etiqueta temporada, s.orden,
         m.goles_local, m.goles_visitante
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.season s on s.id = ce.season_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
    and m.official_status = 'played'
    and m.goles_local is not null and m.goles_visitante is not null
)
select categoria, count(*) partidos,
       round(100.0 * count(*) filter (where goles_local > goles_visitante) / count(*), 1) pct_local,
       round(100.0 * count(*) filter (where goles_local = goles_visitante) / count(*), 1) pct_empate,
       round(100.0 * count(*) filter (where goles_local < goles_visitante) / count(*), 1) pct_visitante,
       round(avg(goles_local), 2) media_local, round(avg(goles_visitante), 2) media_visitante,
       round(avg(goles_local) - avg(goles_visitante), 2) ventaja_local
from partidos
group by 1
order by partidos desc;

with partidos as (
  select s.etiqueta temporada, s.orden, m.goles_local, m.goles_visitante
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.season s on s.id = ce.season_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
    and m.official_status = 'played'
    and m.goles_local is not null and m.goles_visitante is not null
)
select orden, temporada, count(*) partidos,
       round(avg(goles_local + goles_visitante), 2) media_goles,
       round(100.0 * count(*) filter (where goles_local > goles_visitante) / count(*), 1) pct_local
from partidos
group by 1, 2
order by 1;
