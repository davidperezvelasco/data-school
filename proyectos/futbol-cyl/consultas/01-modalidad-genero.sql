-- Fútbol · qué competiciones entran, con cuántos partidos y en qué temporadas.
with cyl as (
  select ce.id ce_id, ce.nombre_publicado, ce.modalidad, ce.genero, ce.categoria,
         ce.provincia, ce.nivel, s.etiqueta temporada, s.orden,
         m.id m_id, m.official_status
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.season s on s.id = ce.season_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
)
select coalesce(modalidad, '(nulo)') modalidad, coalesce(genero, '(nulo)') genero,
       count(*) partidos, count(distinct ce_id) ediciones
from cyl
group by 1, 2
order by partidos desc;
