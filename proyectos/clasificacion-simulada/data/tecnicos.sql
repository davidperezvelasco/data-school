select s.etiqueta temporada, ms.team_entry_id equipo_id, ms.person_id persona_id,
       min(coalesce(m.fecha_prevista, m.played_at::date)) primer_partido,
       count(distinct m.id) partidos
from core.match_staff ms
join core.match m on m.id=ms.match_id
join core.phase_group pg on pg.id=m.phase_group_id
join core.competition_edition ce on ce.id=pg.competition_edition_id
join core.season s on s.id=ce.season_id
join core.federation f on f.id=ce.federation_id
where f.codigo='castilla-leon' and ce.categoria='aficionados'
  and s.etiqueta between '2012-13' and '2026-27' and lower(ms.rol)='entrenador'
group by 1,2,3 order by 1,2,4;
