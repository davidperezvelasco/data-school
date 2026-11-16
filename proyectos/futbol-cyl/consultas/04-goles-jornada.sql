-- Fútbol · goles por jornada: media de goles por partido según el número de jornada.
with partidos as (
  select md.numero jornada, m.goles_local + m.goles_visitante goles
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.matchday md on md.id = m.matchday_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
    and m.official_status = 'played'
    and m.goles_local is not null and m.goles_visitante is not null
)
select jornada, count(*) partidos, round(avg(goles), 3) goles_por_partido,
       sum(goles) goles_totales
from partidos
where jornada between 1 and 38
group by 1
order by 1;
