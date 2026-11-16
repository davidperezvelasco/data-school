with puntos as (
  select m.id partido, m.home_team_entry_id equipo, m.goles_local gf, m.goles_visitante gc,
         case when m.goles_local>m.goles_visitante then 3 when m.goles_local=m.goles_visitante then 1 else 0 end pts
  from core.match m where m.official_status='played' and m.goles_local is not null
  union all
  select m.id, m.away_team_entry_id, m.goles_visitante, m.goles_local,
         case when m.goles_visitante>m.goles_local then 3 when m.goles_local=m.goles_visitante then 1 else 0 end
  from core.match m where m.official_status='played' and m.goles_local is not null
)
select s.etiqueta temporada, a.team_entry_id equipo_id, a.person_id persona_id,
       count(*) partidos, sum(p.pts) puntos_con
from core.appearance a
join puntos p on p.partido=a.match_id and p.equipo=a.team_entry_id
join core.match m on m.id=a.match_id
join core.phase_group pg on pg.id=m.phase_group_id
join core.competition_edition ce on ce.id=pg.competition_edition_id
join core.season s on s.id=ce.season_id
join core.federation f on f.id=ce.federation_id
where f.codigo='castilla-leon' and ce.categoria='aficionados'
  and s.etiqueta between '2012-13' and '2026-27'
group by 1,2,3 having count(*) >= 5 order by 1,2,4 desc;
