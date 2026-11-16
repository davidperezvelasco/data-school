-- Fútbol · goles por partido en cada jornada, separando aficionados (fútbol 11 adulto)
-- del resto de categorías de base, que no se pueden comparar entre sí.
with partidos as (
  select md.numero jornada, goles_local + goles_visitante goles,
         case when ce.categoria = 'aficionados' then 'aficionados' else 'base' end grupo
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.matchday md on md.id = m.matchday_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
    and m.official_status = 'played'
    and m.goles_local is not null and m.goles_visitante is not null
)
select grupo, jornada, count(*) partidos, round(avg(goles), 3) goles_por_partido
from partidos
where jornada between 1 and 38
group by 1, 2
order by 1, 2;
