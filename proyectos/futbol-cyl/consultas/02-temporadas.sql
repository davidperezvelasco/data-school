-- Fútbol · temporadas cubiertas y partidos por temporada.
with cyl as (
  select s.etiqueta temporada, s.orden, m.id m_id, m.official_status
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.season s on s.id = ce.season_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
)
select orden, temporada, count(*) partidos, count(distinct m_id) distintos,
       count(*) filter (where official_status = 'played') jugados
from cyl
group by 1, 2
order by 1;
