-- Fútbol · qué competiciones entran: las mayores por partidos, con su periodo.
with cyl as (
  select ce.id ce_id, ce.nombre_publicado, ce.categoria, ce.modalidad, ce.genero,
         ce.provincia, ce.nivel, ce.ambito, ce.division,
         s.etiqueta temporada, s.orden, m.id m_id
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.season s on s.id = ce.season_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
)
select nombre_publicado, categoria, nivel,
       count(distinct ce_id) ediciones, count(*) partidos,
       min(temporada) desde, max(temporada) hasta,
       string_agg(distinct coalesce(provincia,'(sin provincia)'), ', ') provincias
from cyl
group by 1, 2, 3
order by partidos desc
limit 25;
