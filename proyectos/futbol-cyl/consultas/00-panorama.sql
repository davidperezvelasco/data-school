-- Fútbol · panorama de lo que hay de Castilla y León en la base canónica.
-- Se ejecuta contra `facylf_canonico_4` (servidor). Solo lectura.

with cyl as (
  select ce.id ce_id, ce.nombre_publicado, ce.modalidad, ce.genero, ce.ambito, ce.categoria,
         ce.provincia, ce.nivel, ce.division, s.etiqueta temporada, s.orden,
         m.id m_id, m.official_status, m.goles_local, m.goles_visitante
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.season s on s.id = ce.season_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
)
select 'temporadas' k, count(distinct orden)::text v from cyl
union all select 'primera_temporada', min(orden)::text from cyl
union all select 'ultima_temporada', max(orden)::text from cyl
union all select 'ediciones', count(distinct ce_id)::text from cyl
union all select 'nombres_publicados', count(distinct nombre_publicado)::text from cyl
union all select 'partidos', count(*)::text from cyl
union all select 'jugados', count(*) filter (where official_status = 'played')::text from cyl
union all select 'con_goles', count(*) filter (where goles_local is not null and goles_visitante is not null)::text from cyl
union all select 'modalidades', string_agg(distinct coalesce(modalidad, '(nulo)'), ', ') from cyl
union all select 'generos', string_agg(distinct coalesce(genero, '(nulo)'), ', ') from cyl
union all select 'ambitos', string_agg(distinct coalesce(ambito, '(nulo)'), ', ') from cyl
union all select 'niveles', string_agg(distinct nivel::text, ', ') from cyl
union all select 'estados', string_agg(distinct official_status, ', ') from cyl
union all select 'provincias', string_agg(distinct coalesce(provincia, '(nulo)'), ', ') from cyl;
