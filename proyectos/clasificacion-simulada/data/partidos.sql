select s.etiqueta temporada, pg.id grupo, md.numero jornada, m.id partido,
       coalesce(m.fecha_prevista, m.played_at::date) fecha,
       m.home_team_entry_id local_id, th.nombre_en_fuente local,
       m.away_team_entry_id visitante_id, ta.nombre_en_fuente visitante,
       m.goles_local gl, m.goles_visitante gv
from core.match m
join core.phase_group pg on pg.id=m.phase_group_id
join core.competition_edition ce on ce.id=pg.competition_edition_id
join core.season s on s.id=ce.season_id
join core.federation f on f.id=ce.federation_id
join core.matchday md on md.id=m.matchday_id
join core.team_entry th on th.id=m.home_team_entry_id
join core.team_entry ta on ta.id=m.away_team_entry_id
where f.codigo='castilla-leon' and ce.categoria='aficionados'
  and s.etiqueta between '2012-13' and '2026-27'
  and m.official_status='played' and m.goles_local is not null and m.goles_visitante is not null
order by s.orden, pg.id, md.numero, m.id;
