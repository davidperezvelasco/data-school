select s.etiqueta temporada, a.team_entry_id equipo_id, a.person_id persona_id, count(*) partidos
from core.appearance a
join core.match m on m.id=a.match_id
join core.phase_group pg on pg.id=m.phase_group_id
join core.competition_edition ce on ce.id=pg.competition_edition_id
join core.season s on s.id=ce.season_id
join core.federation f on f.id=ce.federation_id
where f.codigo='castilla-leon' and ce.categoria='aficionados'
  and s.etiqueta between '2012-13' and '2026-27'
group by 1,2,3 having count(*) >= 5 order by 1,2,4 desc;
